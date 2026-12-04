#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/kyocera/kyg01',
    'hardware/qcom-caf/sm8250',
    'hardware/qcom-caf/wlan',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}-vendor' if partition in 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'vendor.qti.hardware.fm@1.0',
        'vendor.qti.imsrtpservice@3.0',
    ): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'system_ext/etc/permissions/moto-telephony.xml': blob_fixup()
        .regex_replace('system/framework', 'system/system_ext/framework'),
    'system_ext/lib64/lib-imsvideocodec.so': blob_fixup()
        .add_needed('libgui_shim.so'),
    'system_ext/priv-app/ims/ims.apk': blob_fixup()
        .apktool_patch('ims-patches'),
    'vendor/etc/init/vendor.qti.hardware.alarm@1.0-service.rc': blob_fixup()
        .regex_replace('    disabled', ''),
    'vendor/lib64/libdpps.so': blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    'vendor/lib64/libwvhidl.so': blob_fixup()
        .add_needed('libcrypto_shim.so'),
    'vendor/lib64/vendor.qti.hardware.camera.postproc@1.0-service-impl.so': blob_fixup()
        .sig_replace('13 0A 00 94', '1F 20 03 D5'),
    'vendor/bin/hw/vendor.qti.hardware.vibrator.service.kyocera': blob_fixup()
        .replace_needed('android.hardware.vibrator-V1-ndk_platform.so', 'android.hardware.vibrator-V1-ndk.so')
        .replace_needed('vendor.qti.hardware.vibrator.impl.so', 'vendor.qti.hardware.vibrator.impl.kyocera.so'),
    'vendor/etc/init/vendor.qti.hardware.vibrator.service.kyocera.rc': blob_fixup()
        .regex_replace('vendor.qti.hardware.vibrator.service', 'vendor.qti.hardware.vibrator.service.kyocera'),
    'vendor/lib64/vendor.qti.hardware.vibrator.impl.kyocera.so': blob_fixup()
        .replace_needed('android.hardware.vibrator-V1-ndk_platform.so', 'android.hardware.vibrator-V1-ndk.so'),
    'vendor/etc/libnfc-nxp.conf': blob_fixup()
        .regex_replace(r'(DEFAULT_ISODEP_ROUTE\s*=\s*)0x01\b', r'\g<1>0xC0')
        .regex_replace(r'(DEFAULT_SYS_CODE_ROUTE\s*=\s*)0x01\b', r'\g<1>0xC0')
        .regex_replace(r'(DEFAULT_OFFHOST_ROUTE\s*=\s*)0x01\b', r'\g<1>0xC0')
        .regex_replace(r'(OFFHOST_ROUTE_ESE\s*=\s*\{\s*)01\b', r'\g<1>C0')
        .add_line_if_missing('DEFAULT_NFCF_ROUTE=0xC0'),
}  # fmt: skip

module = ExtractUtilsModule(
    'kyg01',
    'kyocera',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=True,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
