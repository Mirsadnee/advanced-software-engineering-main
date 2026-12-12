from reservation import Reservation


class ReservationRecords:
    """Keeps the local payment and reservation records."""

    def __init__(self):
        self.charges = []
        self.rows = []

    def record(self, student, course, cents):
        self.charges.append(cents)
        self.rows.append(Reservation(student.name, course.title, cents))
