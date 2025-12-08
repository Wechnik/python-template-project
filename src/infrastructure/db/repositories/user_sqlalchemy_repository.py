from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.user import UserEntity
from src.domain.value_objects.email_vo import EmailVO
from src.domain.value_objects.user_id_vo import UserIdVO
from src.infrastructure.db.mappers.user import UserMapper
from src.infrastructure.db.models.user import UserModel


class UserSQLAlchemyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, user: UserEntity) -> UserEntity:
        model = UserMapper.to_model(user)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return UserMapper.to_entity(model)

    async def get_by_id(self, user_id: UserIdVO) -> UserEntity | None:
        result = await self._session.execute(select(UserModel).where(UserModel.id == user_id.value))
        model = result.scalar_one_or_none()
        return UserMapper.to_entity(model) if model else None

    async def get_by_email(self, email: EmailVO) -> UserEntity | None:
        result = await self._session.execute(
            select(UserModel).where(UserModel.email == email.value)
        )
        model = result.scalar_one_or_none()
        return UserMapper.to_entity(model) if model else None
