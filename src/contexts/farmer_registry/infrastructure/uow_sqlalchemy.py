from src.shared_kernel.infrastructure.db.session import SessionLocal
from .repositories.farmer_repo_sqlalchemy import SqlAlchemyFarmerRepository
from ..application.uow import UnitOfWork


class SqlAlchemyUnitOfWork(UnitOfWork):
    def __init__(self, session_factory=SessionLocal):
        self._session_factory = session_factory
        self.session = None
        self.farmers = None

    def __enter__(self):
        self.session = self._session_factory()
        self.farmers = SqlAlchemyFarmerRepository(self.session)
        return self

    def __exit__(self, exc_type, *_):
        if exc_type:
            self.rollback()
        self.session.close()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()
