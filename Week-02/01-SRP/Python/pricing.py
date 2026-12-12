class CoursePricing:
    """Calculates a student's course fee according to their plan."""

    def calculate(self, course, student):
        if student.plan == "STUDENT":
            return course.fee * 90 // 100
        return course.fee
