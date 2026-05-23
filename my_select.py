from sqlalchemy import desc, func, select

from app.db import SessionLocal
from app.models import Grade, Group, Student, Subject, Teacher


def select_1():
    with SessionLocal() as session:
        stmt = (
            select(Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
            .join(Grade, Grade.student_id == Student.id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(5)
        )
        return session.execute(stmt).all()


def select_2(subject_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
            .join(Grade, Grade.student_id == Student.id)
            .where(Grade.subject_id == subject_id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(1)
        )
        return session.execute(stmt).first()


def select_3(subject_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Group.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .where(Grade.subject_id == subject_id)
            .group_by(Group.id)
            .order_by(Group.name)
        )
        return session.execute(stmt).all()


def select_4():
    with SessionLocal() as session:
        stmt = select(func.round(func.avg(Grade.grade), 2))
        return session.execute(stmt).scalar()


def select_5(teacher_id: int):
    with SessionLocal() as session:
        stmt = select(Subject.name).where(Subject.teacher_id == teacher_id).order_by(Subject.name)
        return session.execute(stmt).scalars().all()


def select_6(group_id: int):
    with SessionLocal() as session:
        stmt = select(Student.fullname).where(Student.group_id == group_id).order_by(Student.fullname)
        return session.execute(stmt).scalars().all()


def select_7(group_id: int, subject_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Student.fullname, Grade.grade, Grade.grade_date)
            .join(Grade, Grade.student_id == Student.id)
            .where(Student.group_id == group_id).where(Grade.subject_id == subject_id) 
            .order_by(Student.fullname, Grade.grade_date)
        )
        return session.execute(stmt).all()


def select_8(teacher_id: int):
    with SessionLocal() as session:
        stmt = (
            select(func.round(func.avg(Grade.grade), 2))
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Subject.teacher_id == teacher_id)
        )
        return session.execute(stmt).scalar()


def select_9(student_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .where(Grade.student_id == student_id)
            .distinct()
            .order_by(Subject.name)
        )
        return session.execute(stmt).scalars().all()


def select_10(student_id: int, teacher_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .where(Grade.student_id == student_id).where(Subject.teacher_id == teacher_id)
            .distinct()
            .order_by(Subject.name)
        )
        return session.execute(stmt).scalars().all()