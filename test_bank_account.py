import unittest

from bank_account import BankAccount


class BankAccountTests(unittest.TestCase):
    def test_default_balance(self):
        account = BankAccount("Aslam")
        self.assertEqual(account.balance, 0)

    def test_deposit(self):
        account = BankAccount("Aslam", 100)
        self.assertTrue(account.deposit(50))
        self.assertEqual(account.balance, 150)

    def test_withdraw(self):
        account = BankAccount("Aslam", 100)
        self.assertTrue(account.withdraw(30))
        self.assertEqual(account.balance, 70)

    def test_insufficient_funds(self):
        account = BankAccount("Aslam", 100)
        self.assertFalse(account.withdraw(101))
        self.assertEqual(account.balance, 100)

    def test_negative_deposit_rejected(self):
        account = BankAccount("Aslam", 100)
        self.assertFalse(account.deposit(-10))
        self.assertEqual(account.balance, 100)


if __name__ == "__main__":
    unittest.main()
