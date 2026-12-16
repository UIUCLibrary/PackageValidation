from dcc_qc import packages
from dcc_qc.packages import abs_package
from dcc_qc.profiles.profile import AbsProfile
from dcc_qc.validator.validator import HathiSubmitValidator


class HathiSubmit(AbsProfile):
    profile_name = "HathiSubmit"

    @property
    def get_package_type(self) -> abs_package.AbsPackage:
        x = packages.create_package("HathiSubmit")
        return x

    def create_validate_package_task(self, package):
        package_validator = HathiSubmitValidator()
        my_task = package_validator.get_validation_task(package)
        return my_task
