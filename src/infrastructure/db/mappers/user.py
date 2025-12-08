from src.domain.entities.user import UserEntity
from src.domain.value_objects.email_vo import EmailVO
from src.domain.value_objects.user_id_vo import UserIdVO
from src.infrastructure.db.models.user import UserModel


class UserMapper:
    @staticmethod
    def to_entity(model: UserModel) -> UserEntity:
        return UserEntity(
            id=UserIdVO(model.id),
            email=EmailVO(model.email),
            password_hash=model.password_hash,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(entity: UserEntity) -> UserModel:
        return UserModel(
            id=entity.id.value,
            email=entity.email.value,
            password_hash=entity.password_hash,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )
