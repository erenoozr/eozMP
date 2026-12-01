"""
Only one eozMP at a time: the lock file decides, a second start calls the first one forward, and a lock left by
a copy that died doesn't block the next start. Lock files and pipe names are made up per test, never eozMP's own.
Run alone with:   python -m unittest discover tests -p "test_single_instance.py"
"""
import os
import subprocess
import sys
import unittest
import uuid

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtCore import QCoreApplication, QEvent  # noqa: E402

from test_core import TempDirTest, mp  # noqa: E402
from test_mpv_engine import wait_for  # noqa: E402

HOLDER = r'''
import sys, time
from PyQt6.QtCore import QLockFile
lock = QLockFile(sys.argv[1])
lock.setStaleLockTime(0)
assert lock.tryLock(0)
print("locked", flush=True)
time.sleep(60)
'''


class InstanceGuardTest(TempDirTest):
    def setUp(self):
        super().setUp()
        self.lock = self.tmp / "instance.lock"
        self.name = f"eozMP-test-{uuid.uuid4().hex}"
        self.guards = []

    def tearDown(self):
        for g in self.guards:
            if g.server is not None:
                g.server.close()
            if g.lock is not None:
                g.lock.unlock()
            g.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
        super().tearDown()

    def guard(self):
        g = mp.InstanceGuard(self.name, lock_path=self.lock)
        self.guards.append(g)
        return g

    def test_a_second_start_calls_the_first_one_forward(self):
        first, second = self.guard(), self.guard()
        self.assertTrue(first.claim())
        self.assertFalse(second.claim())
        shown = []
        first.show_me.connect(lambda: shown.append(1))
        self.assertTrue(second.ask_to_show())
        self.assertTrue(wait_for(lambda: shown, 5))

    def test_nobody_answering_means_closing(self):
        self.assertFalse(self.guard().ask_to_show(timeout_ms=300))

    def test_another_process_holds_the_lock_until_it_is_gone(self):
        holder = subprocess.Popen([sys.executable, "-c", HOLDER, str(self.lock)], stdout=subprocess.PIPE, text=True)
        self.addCleanup(holder.stdout.close)
        self.addCleanup(lambda: holder.poll() is None and holder.kill())
        self.assertEqual(holder.stdout.readline().strip(), "locked")
        self.assertFalse(self.guard().claim())
        holder.kill()      # dies without unlocking, like a crash or os._exit: the file stays behind
        holder.wait()
        self.assertTrue(self.lock.exists())
        self.assertTrue(self.guard().claim())

    def test_a_restart_waits_for_the_old_copy_to_let_go(self):
        old = self.guard()
        self.assertTrue(old.claim())
        import threading
        import time
        threading.Timer(0.3, old.lock.unlock).start()      # the old copy finishes closing a moment later
        start = time.monotonic()
        self.assertTrue(self.guard().claim(wait_ms=5000))
        self.assertGreater(time.monotonic() - start, 0.2)

    def test_each_windows_user_gets_their_own_pipe(self):
        a = mp.InstanceGuard(lock_path=self.tmp / "a" / "x.lock")
        b = mp.InstanceGuard(lock_path=self.tmp / "b" / "x.lock")
        self.guards += [a, b]
        self.assertNotEqual(a.name, b.name)


if __name__ == "__main__":
    unittest.main()
