import unittest
from src.pgclient2 import connect_to_db

class TestDatabase(unittest.TestCase):

    def test_connect_to_db(self):
        conn = connect_to_db("localhost", "postgres", "password")
        self.assertIsNotNone(conn)
        conn.close()

if __name__ == "__main__":
    unittest.main()
