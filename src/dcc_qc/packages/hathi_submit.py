import os

from dcc_qc.packages.abs_package import AbsPackage, PackageItem


class HathiSubmitPackage(AbsPackage):
    @staticmethod
    def get_packages(path):
        for package_path in filter(lambda x: x.is_dir(), os.scandir(path)):
            yield PackageItem(
                root=package_path.path,
                identifier=package_path.name,
                directories={
                    "access": package_path.path,
                },
            )
