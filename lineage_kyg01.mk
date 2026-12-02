#
# Copyright (C) 2026 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from kyg01 device
$(call inherit-product, device/kyocera/kyg01/device.mk)

# Inherit some common Lineage stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

# WitAqua stuff
PROCESSOR_INFO := Qualcomm Snapdragon 765
WITAQUA_MAINTAINER := kailua

PRODUCT_NAME := lineage_kyg01
PRODUCT_DEVICE := kyg01
PRODUCT_MANUFACTURER := kyocera
PRODUCT_BRAND := KYOCERA
PRODUCT_MODEL := KYG01

PRODUCT_GMS_CLIENTID_BASE := android-kyocera

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="KYG01_jp_kdi-user 12 SKQ1.220303.001 3.190VE.0667.a release-keys" \
    BuildFingerprint="KYOCERA/KYG01_jp_kdi/KYG01:12/SKQ1.220303.001/3.190VE.0667.a:user/release-keys"
