import setuptools
try:
    import numpy as np
except ImportError:
    print("Please install Numpy first. e.g. pip install numpy")
    exit(1)

# Every SIMD kernel in c/utils.cpp (AVX-512F on x86, SVE on aarch64) carries a function-level target attribute,
# so no arch flags are required.
# Built against CPython's stable ABI (abi3) so a single wheel per platform works across Python versions.
module_utils = setuptools.extension.Extension(
    'ssam.utils',
    sources=["c/utils.cpp"],
    extra_compile_args=["-fopenmp"],
    extra_link_args=["-fopenmp"],
    include_dirs=[np.get_include()],
    py_limited_api=True,
    define_macros=[("Py_LIMITED_API", "0x03090000")],
)

setuptools.setup(
    ext_modules=[module_utils],
    options={"bdist_wheel": {"py_limited_api": "cp39"}},
)
