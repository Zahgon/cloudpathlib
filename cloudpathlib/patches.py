import builtins
import glob
import os
import os.path

from cloudpathlib.exceptions import InvalidGlobArgumentsError

from .cloudpath import CloudPath


def _check_first_arg(*args, **kwargs):
    pass


def _check_first_arg_first_index(*args, **kwargs):
    pass


def _check_first_arg_or_root_dir(*args, **kwargs):
    pass


def _patch_factory(original_version, cpl_version, cpl_check=_check_first_arg):
    pass


class _OpenPatch:
    def __init__(self, original_open=None):
        if original_open is None:
            original_open = builtins.open

        self._orig_open = original_open
        self._orig_fspath = CloudPath.__fspath__
        self.patched = _patch_factory(
            original_open,
            CloudPath.open,
        )

        # patch immediately so a plain call works
        builtins.open = self.patched
        CloudPath.__fspath__ = lambda x: x

    def __enter__(self):
        return builtins.open

    def __exit__(self, exc_type, exc_value, traceback):
        builtins.open = self._orig_open
        CloudPath.__fspath__ = self._orig_fspath


def patch_open(original_open=None):
    return _OpenPatch(original_open)


def _cloudpath_fspath(path):
    pass


def _cloudpath_os_listdir(path="."):
    pass


def _cloudpath_lstat(path, *, dir_fd=None):
    pass


def _cloudpath_mkdir(path, *, dir_fd=None):
    pass


def _cloudpath_os_makedirs(name, mode=0o777, exist_ok=False):
    pass


def _cloudpath_os_remove(path, *, dir_fd=None):
    pass


def _cloudpath_os_removedirs(name):
    pass


def _cloudpath_os_rename(src, dst, *, src_dir_fd=None, dst_dir_fd=None):
    pass


def _cloudpath_os_renames(old, new):
    pass


def _cloudpath_os_replace(src, dst, *, src_dir_fd=None, dst_dir_fd=None):
    pass


def _cloudpath_os_rmdir(path, *, dir_fd=None):
    pass


def _cloudpath_os_scandir(path="."):
    pass


def _cloudpath_os_stat(path, *, dir_fd=None, follow_symlinks=True):
    pass


def _cloudpath_os_unlink(path, *, dir_fd=None):
    pass


def _cloudpath_os_walk(top, topdown=True, onerror=None, followlinks=False):
    # pathlib.Path.walk returns dirs and files as string, not Path objects
    # we follow the same convention, but since these could get used downstream,
    # this method may need to be changed to return absolute CloudPath objects
    # if it becomes a compatibility problem with major downstream libraries
    pass


def _cloudpath_os_path_basename(path):
    pass


def __common(parts):
    pass


def _cloudpath_os_path_commonpath(paths):
    pass


def _cloudpath_os_path_commonprefix(list):
    pass


def _cloudpath_os_path_dirname(path):
    pass


def _cloudpath_os_path_getatime(path):
    pass


def _cloudpath_os_path_getmtime(path):
    pass


def _cloudpath_os_path_getctime(path):
    pass


def _cloudpath_os_path_getsize(path):
    pass


def _cloudpath_os_path_join(path, *paths):
    pass


def _cloudpath_os_path_split(path):
    pass


def _cloudpath_os_path_splitext(path):
    pass


class _OSPatch:
    def __init__(self):
        os_level = [
            ("fspath", os.fspath, _cloudpath_fspath),
            ("listdir", os.listdir, _cloudpath_os_listdir),
            ("lstat", os.lstat, _cloudpath_lstat),
            ("mkdir", os.mkdir, _cloudpath_mkdir),
            ("makedirs", os.makedirs, _cloudpath_os_makedirs),
            ("remove", os.remove, _cloudpath_os_remove),
            ("removedirs", os.removedirs, _cloudpath_os_removedirs),
            ("rename", os.rename, _cloudpath_os_rename),
            ("renames", os.renames, _cloudpath_os_renames),
            ("replace", os.replace, _cloudpath_os_replace),
            ("rmdir", os.rmdir, _cloudpath_os_rmdir),
            ("scandir", os.scandir, _cloudpath_os_scandir),
            ("stat", os.stat, _cloudpath_os_stat),
            ("unlink", os.unlink, _cloudpath_os_unlink),
            ("walk", os.walk, _cloudpath_os_walk),
        ]

        self.os_originals = {}

        for name, original, cloud in os_level:
            self.os_originals[name] = original
            patched = _patch_factory(original, cloud)
            setattr(os, name, patched)

        os_path_level = [
            ("basename", os.path.basename, _cloudpath_os_path_basename, _check_first_arg),
            (
                "commonpath",
                os.path.commonpath,
                _cloudpath_os_path_commonpath,
                _check_first_arg_first_index,
            ),
            (
                "commonprefix",
                os.path.commonprefix,
                _cloudpath_os_path_commonprefix,
                _check_first_arg_first_index,
            ),
            ("dirname", os.path.dirname, _cloudpath_os_path_dirname, _check_first_arg),
            ("exists", os.path.exists, CloudPath.exists, _check_first_arg),
            ("getatime", os.path.getatime, _cloudpath_os_path_getatime, _check_first_arg),
            ("getmtime", os.path.getmtime, _cloudpath_os_path_getmtime, _check_first_arg),
            ("getctime", os.path.getctime, _cloudpath_os_path_getctime, _check_first_arg),
            ("getsize", os.path.getsize, _cloudpath_os_path_getsize, _check_first_arg),
            ("isfile", os.path.isfile, CloudPath.is_file, _check_first_arg),
            ("isdir", os.path.isdir, CloudPath.is_dir, _check_first_arg),
            ("join", os.path.join, _cloudpath_os_path_join, _check_first_arg),
            ("split", os.path.split, _cloudpath_os_path_split, _check_first_arg),
            ("splitext", os.path.splitext, _cloudpath_os_path_splitext, _check_first_arg),
        ]

        self.os_path_originals = {}

        for name, original, cloud, check in os_path_level:
            self.os_path_originals[name] = original
            patched = _patch_factory(original, cloud, cpl_check=check)
            setattr(os.path, name, patched)

    def __enter__(self):
        return

    def __exit__(self, exc_type, exc_value, traceback):
        for name, original in self.os_originals.items():
            setattr(os, name, original)

        for name, original in self.os_path_originals.items():
            setattr(os.path, name, original)


def patch_os_functions():
    return _OSPatch()


def _get_root_dir_pattern_from_pathname(pathname):
    # get first wildcard
    pass


def _cloudpath_glob_iglob(
    pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False
):
    # if both are cloudpath, root_dir and pathname must share a parent, otherwise we don't know
    # where to start the pattern
    pass


def _cloudpath_glob_glob(
    pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False
):
    pass


class _GlobPatch:
    def __init__(self):
        self.original_glob = glob.glob
        self.original_iglob = glob.iglob

        self.patched_glob = _patch_factory(
            self.original_glob,
            _cloudpath_glob_glob,
            cpl_check=_check_first_arg_or_root_dir,
        )

        self.patched_iglob = _patch_factory(
            self.original_iglob,
            _cloudpath_glob_iglob,
            cpl_check=_check_first_arg_or_root_dir,
        )

    def __enter__(self):
        glob.glob = self.patched_glob
        glob.iglob = self.patched_iglob
        return

    def __exit__(self, exc_type, exc_value, traceback):
        glob.glob = self.original_glob
        glob.iglob = self.original_iglob


def patch_glob():
    return _GlobPatch()


class _PatchAllBuiltins:
    def __init__(self):
        self.patch_open = patch_open()
        self.patch_os_functions = patch_os_functions()
        self.patch_glob = patch_glob()

    def __enter__(self):
        self.patch_open.__enter__()
        self.patch_os_functions.__enter__()
        self.patch_glob.__enter__()
        return

    def __exit__(self, exc_type, exc_value, traceback):
        self.patch_open.__exit__(exc_type, exc_value, traceback)
        self.patch_os_functions.__exit__(exc_type, exc_value, traceback)
        self.patch_glob.__exit__(exc_type, exc_value, traceback)


def patch_all_builtins():
    return _PatchAllBuiltins()
