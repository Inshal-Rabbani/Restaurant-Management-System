"""Compile in a temporary directory and test the console checkout with sample input."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class Checkout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.exe = Path(temp.name) / ("restaurant.exe" if os.name == "nt" else "restaurant")
        subprocess.run(["g++", "-std=c++11", str(ROOT / "Restaurant-Management-System.cpp"),
                        "-o", str(cls.exe)], check=True)

    def test_pizza(self):
        for n, total in [(1, "6.00"), (5, "28.50"), (10, "54.00")]:
            with self.subTest(quantity=n):
                result = subprocess.run([str(self.exe)], text=True, input=f"3\n12\n{n}\nN\n100\n",
                                        capture_output=True, check=True, timeout=5)
                self.assertIn("PAYMENT COMPLETE", result.stdout)
                self.assertIn("$" + total, result.stdout)
                self.assertIn(f"Your change: ${100 - float(total):.2f}", result.stdout)


if __name__ == "__main__":
    unittest.main()
