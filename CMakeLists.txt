# test_AurPackages: checks of the AUR package recipes (PKGBUILD / .SRCINFO). The original repository had NO tests.
# Offline: syntax check of every PKGBUILD and .SRCINFO == `makepkg --printsrcinfo` (skipped, exit 77, if makepkg is missing).
# Nothing is built or downloaded (no makepkg -s, no sources).
#
#   cmake -S test_AurPackages -B build && ctest --test-dir build --output-on-failure
cmake_minimum_required(VERSION 3.22)
project(ownaurrepos_tests VERSION 1.0.0 LANGUAGES NONE)

set(OAR_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../src_AurPackages" CACHE PATH
    "Path of the package recipes repository (src_AurPackages)")
set(OAR_DOC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../doc_AurPackages" CACHE PATH
    "Path of the documentation repository (doc_AurPackages)")
get_filename_component(OAR_SRC_DIR "${OAR_SRC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
get_filename_component(OAR_DOC_DIR "${OAR_DOC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
if(NOT EXISTS "${OAR_SRC_DIR}/badged-bin/PKGBUILD")
  message(FATAL_ERROR
    "test_AurPackages: the recipes (src_AurPackages) were not found at '${OAR_SRC_DIR}'.\n"
    "Clone/place src_AurPackages next to test_AurPackages, or pass -DOAR_SRC_DIR=/path/to/src_AurPackages.")
endif()
if(NOT EXISTS "${OAR_DOC_DIR}/AGENTS.md")
  message(STATUS "test_AurPackages: doc_AurPackages not found at '${OAR_DOC_DIR}' (no test needs it).")
endif()

find_package(Python3 REQUIRED COMPONENTS Interpreter)
enable_testing()

add_test(NAME aur_recipes_srcinfo
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/srcinfo_check.py "${OAR_SRC_DIR}")
set_tests_properties(aur_recipes_srcinfo PROPERTIES SKIP_RETURN_CODE 77)
