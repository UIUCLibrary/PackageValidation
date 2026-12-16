from dcc_qc import packages, tasks
from dcc_qc.packages import abs_package
from dcc_qc.profiles.profile import AbsProfile
from dcc_qc.validator.validator import HathiLabValidator


class HathiLab(AbsProfile):
    profile_name = "HathiLab"

    def create_validate_package_task(self, package) -> tasks.Task:
        validator = HathiLabValidator()
        my_task = validator.get_validation_task(package)
        return my_task

    @property
    def get_package_type(self) -> abs_package.AbsPackage:
        x = packages.create_package("Hathi")
        return x
