#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/sm8350-common',
    'hardware/qcom-caf/sm8350',
    'hardware/qcom-caf/wlan',
    'hardware/xiaomi',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
    'vendor/xiaomi/redwood',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'libmmosal',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
        'vendor.qti.diaghal@1.0',
        'vendor.qti.hardware.iop@2.0',
        'vendor.qti.qspmhal@1.0',
    ): lib_fixup_vendor_suffix,
    (
        'libOmxCore',
    ): lib_fixup_remove,
}

blob_fixups: blob_fixups_user_type = {
    'system/framework/WfdCommon.jar': blob_fixup()
        .apktool_patch('blob-patches/WfdCommon.patch'),
    'system_ext/lib64/libwfdservice.so': blob_fixup()
        .replace_needed('android.media.audio.common.types-V4-cpp.so', 'android.media.audio.common.types-V5-cpp.so'),
    ('vendor/etc/media_lahaina/video_system_specs.json', 'vendor/etc/media_shima_v1/video_system_specs.json', 'vendor/etc/media_yupik_v1/video_system_specs.json'): blob_fixup()
        .regex_replace('"max_retry_alloc_output_timeout": 10000,', '"max_retry_alloc_output_timeout": 0,'),
    'vendor/etc/vintf/manifest/c2_manifest_vendor.xml': blob_fixup()
        .regex_replace('.*ozoaudio.*\n?', '')
        .regex_replace('.*dolby.*\n?', ''),
    'vendor/lib64/android.hardware.secure_element@1.0-impl.so': blob_fixup()
        .remove_needed('android.hidl.base@1.0.so'),
    ('vendor/lib64/libdlbdsservice.so', 'vendor/lib/libstagefright_soft_ac4dec.so', 'vendor/lib/libstagefright_soft_ddpdec.so', 'vendor/lib64/hw/displayfeature.default.so'): blob_fixup()
        .replace_needed('libstagefright_foundation.so', 'libstagefright_foundation-v33.so'),
    'vendor/etc/seccomp_policy/atfwd@2.0.policy': blob_fixup()
        .add_line_if_missing('gettid: 1'),
    'system_ext/etc/seccomp_policy/perfservice.policy': blob_fixup()
        .add_line_if_missing('lseek: 1'),
    'vendor/etc/seccomp_policy/qcrilnr@2.0.policy': blob_fixup()
        .regex_replace(r'^prctl:.*$', 'prctl: 1')
        .regex_replace(r'^socket:.*$', 'socket: 1')
        .regex_replace(r'^mmap:.*$', 'mmap: 1')
        .regex_replace(r'^mprotect:.*$', 'mprotect: 1')
        .add_line_if_missing('fchmod: 1')
        .add_line_if_missing('eventfd2: 1')
        .add_line_if_missing('sysinfo: 1')
        .add_line_if_missing('rseq: 1')
        .add_line_if_missing('membarrier: 1')
        .add_line_if_missing('faccessat2: 1')
        .add_line_if_missing('statx: 1')
        .add_line_if_missing('epoll_pwait2: 1')
        .add_line_if_missing('clock_nanosleep: 1')
        .add_line_if_missing('set_robust_list: 1')
        .add_line_if_missing('get_robust_list: 1')
        .add_line_if_missing('prlimit64: 1')
        .add_line_if_missing('sched_yield: 1')
        .add_line_if_missing('mkdirat: 1')
        .add_line_if_missing('renameat: 1')
        .add_line_if_missing('renameat2: 1')
        .add_line_if_missing('fsync: 1')
        .add_line_if_missing('getppid: 1')
        .add_line_if_missing('clone3: 1')
        .add_line_if_missing('fchmodat2: 1'),
    'vendor/etc/msm_irqbalance.conf': blob_fixup()
        .regex_replace('IGNORED_IRQ=27,23,38', 'IGNORED_IRQ=27,23,38,115,332'),
    ('vendor/lib/c2.dolby.client.so', 'vendor/lib64/c2.dolby.client.so'): blob_fixup()
        .add_needed('dolbycodec_shim.so'),
    ('vendor/lib64/mediadrm/libwvdrmengine.so', 'vendor/lib64/libwvhidl.so'): blob_fixup()
        .add_needed('libcrypto_shim.so')
        .replace_needed('libcrypto.so','libcrypto-v33.so'),
    ('vendor/lib64/libdpps.so', 'vendor/lib64/libsnapdragoncolor-manager.so'): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    'vendor/lib64/libmisight.so': blob_fixup()
        .add_needed('libjsoncpp_shim.so'),
    'vendor/lib/libcodec2_hidl@1.0_vendor.so': blob_fixup()
        .add_needed('libbase_shim.so')
        .add_needed('dolbycodec2_shim.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'sm8350-common',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
