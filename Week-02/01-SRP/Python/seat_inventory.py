class SeatInventory:
    """Checks course capacity and reserves an available seat."""

    def has_available_seat(self, course):
        return course.seats > 0

    def reserve_seat(self, course):
        course.seats -= 1
