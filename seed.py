import random
from datetime import date, timedelta

from faker import Faker
from sqlalchemy import delete

from app.db import SessionLocal
from app.models import Grade, Group, Student, Subject, Teacher


fake = Faker()


def random_date_within_last_year() -> date:
    return date.today() - timedelta(days=random.randint(1, 365))


def seed_database() -> None:
    with SessionLocal() as session:
        session.execute(delete(Grade))
        session.execute(delete(Student))
        session.execute(delete(Subject))
        session.execute(delete(Teacher))
        session.execute(delete(Group))
        session.commit()

        groups = [Group(name=name) for name in ("AD-101", "BD-202", "CD-303")]
        session.add_all(groups)
        session.flush()

        teachers = [Teacher(fullname=fake.name()) for _ in range(random.randint(3, 5))]
        session.add_all(teachers)
        session.flush()

        subject_names = [
            "Mathematics",
            "Physics",
            "Chemistry",
            "Biology",
            "History",
            "Literature",
            "Programming",
            "Databases",
        ]
        random.shuffle(subject_names)
        subjects = [
            Subject(name=name, teacher_id=random.choice(teachers).id)
            for name in subject_names[: random.randint(5, 8)]
        ]
        session.add_all(subjects)
        session.flush()

        students = [
            Student(fullname=fake.name(), group_id=random.choice(groups).id)
            for _ in range(random.randint(30, 50))
        ]
        session.add_all(students)
        session.flush()

        grades = []
        for student in students:
            attempts = random.randint(10, 20)
            for _ in range(attempts):
                subject = random.choice(subjects)
                grades.append(
                    Grade(
                        student_id=student.id,
                        subject_id=subject.id,
                        grade=random.randint(60, 100),
                        grade_date=random_date_within_last_year(),
                    )
                )

        session.add_all(grades)
        session.commit()


if __name__ == "__main__":
    seed_database()