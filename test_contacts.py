import unittest
from contacts_manager import validate_phone, validate_email, add_contact

class TestContactValidations(unittest.TestCase):

    def test_validate_phone_valid(self):
        self.assertTrue(validate_phone('+1 555-123-4567'))
        self.assertTrue(validate_phone('5551234567'))
        self.assertTrue(validate_phone('(555) 123-4567'))
        self.assertTrue(validate_phone('+91-9876543210'))

    def test_validate_phone_invalid(self):
        self.assertFalse(validate_phone('12345'))
        self.assertFalse(validate_phone('phone'))
        self.assertFalse(validate_phone(''))

    def test_validate_email_valid(self):
        self.assertTrue(validate_email('alice@example.com'))
        self.assertTrue(validate_email('bob.smith@example.co.uk'))

    def test_validate_email_invalid(self):
        self.assertFalse(validate_email('alice@'))
        self.assertFalse(validate_email('alice.com'))
        self.assertFalse(validate_email(''))

    def test_add_contact_success(self):
        contacts = {}
        ok = add_contact(contacts, 'Test User', '+1 555 000 1111', 'test.user@example.com', 'Somewhere', 'Friends')
        self.assertTrue(ok)
        self.assertIn('Test User', contacts)

    def test_add_contact_fail(self):
        contacts = {}
        ok = add_contact(contacts, '', '12345', 'invalid', '', '')
        self.assertFalse(ok)

if __name__ == '__main__':
    unittest.main()
