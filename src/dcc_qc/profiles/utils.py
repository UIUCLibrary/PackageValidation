from .profile import AbsProfile
from .profile_factory import ProfileFactory


def get_available():
    factory = ProfileFactory()
    return factory.profiles.keys()


def get_profile(factory_name) -> AbsProfile:
    factory = ProfileFactory()
    new_profile = factory.create_instance(factory_name.lower())
    return new_profile
