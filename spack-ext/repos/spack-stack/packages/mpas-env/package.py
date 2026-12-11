# Copyright 2013-2022 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class MpasEnv(BundlePackage):
    """Development environment for e"""

    homepage = "https://github.com/ufs-community/MPAS-Model"
    git = "https://github.com/ufs-community/MPAS-Model.git"

    maintainers("???")

    version("???")

    variant(
        description="Build a libraries needed by MPAS-Model on Ursa",
    )

    depends_on("parallel-netcdf", type="run")
    depends_on("parallelio", type="run")

    # There is no need for install() since there is no code.
