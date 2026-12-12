from confirmation_notifier import ConfirmationNotifier
from pricing import CoursePricing
from reservation_records import ReservationRecords
from seat_inventory import SeatInventory


class ReservationService:
    def __init__(self, course, pricing=None, records=None, notifier=None, inventory=None):
        self.course = course
        self.pricing = pricing or CoursePricing()
        self.records = records or ReservationRecords()
        self.notifier = notifier or ConfirmationNotifier()
        self.inventory = inventory or SeatInventory()

    @property
    def charges(self):
        return self.records.charges

    @property
    def rows(self):
        return self.records.rows

    @property
    def messages(self):
        return self.notifier.messages

    def reserve(self, student):
        if not self.inventory.has_available_seat(self.course):
            return "FULL"
        total = self.pricing.calculate(self.course, student)
        self.records.record(student, self.course, total)
        self.inventory.reserve_seat(self.course)
        self.notifier.notify(student, self.course, total)
        return "CONFIRMED"
