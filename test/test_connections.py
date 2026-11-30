import unittest
from power_grid.connections import Connections

class test_connections(unittest.TestCase):
    def setUp(self) -> None:
        self.connection_manager: Connections = Connections([
            ("a", "b", 3),
            ("a", "i", 10),
            ("b", "c", 2),
            ("b", "d", 5),
            ("c", "g", 5),
            ("d", "f", 7),
            ("e", "f", 4),
            ("f", "i", 4),
            ("g", "h", 1),
            ("d", "h", 12)
        ])

