# SPDX-License-Identifier: GPL-2.0-or-later

pmbus_registers = [
[0x00, "PAGE"                                        , "r/w",  1, 3],
[0x01, "OPERATION"                                   , "r/w",  1, 3],
[0x03, "CLEAR_FAULTS"                                , "send", 0, 3],
[0x07, "LAST_FAULT_BLOCK"                            , "r/w",  2, 1],
[0x08, "CLEAR_LAST_FAULT"                            , "send", 0, 3],
[0x15, "STORE_USER_ALL"                              , "send", 0, 3],
[0x16, "RESTORE_USER_ALL"                            , "send", 0, 3],
[0x1B, "IDROOP_CTRL"                                 , "r/w",  2, 2],
[0x1D, "MFR_EEPROM CTRL"                             , "r/w",  2, 1],
[0x1E, "PSYS_WARN_FILT_CNT"                          , "r/w",  1, 1],
[0x21, "VOUT_COMMAND"                                , "r/w",  2, 3],
[0x22, "MFR_VOUT_TRIM"                               , "r/w",  2, 3],
[0x23, "VOUT_CAL_OFFSET"                             , "r/w",  2, 3],
[0x24, "MFR_VOUT_MAX"                                , "r/w",  2, 3],
[0x25, "VOUT_MARGIN_HIGH"                            , "r/w",  2, 3],
[0x26, "VOUT_MARGIN_LOW"                             , "r/w",  2, 3],
[0x2B, "MFR_IMMEDIATE_SET"                           , "r/w",  2, 3],
[0x2C, "SNS_PICK"                                    , "r/w",  2, 1],
[0x2D, "MFR_ADC_SET"                                 , "r/w",  2, 1],
[0x2E, "MFR_PROTECT_CFG"                             , "r/w",  2, 1],
[0x2F, "MFR_DEBUG"                                   , "r/w",  2, 3],
[0x35, "VIN_ON"                                      , "r/w",  2, 1],
[0x36, "VIN_OFF"                                     , "r/w",  2, 1],
[0x38, "IOUT_CAL_GAIN"                               , "r/w",  2, 3],
[0x39, "IOUT_CAL_OFFSET"                             , "r/w",  2, 3],
[0x55, "VIN_OV_FAULT_LIMIT"                          , "r/w",  2, 1],
[0x58, "VIN_UV_WARNING_LIMIT"                        , "r/w",  2, 1],
[0x72, "SVID_REG_80H_81H"                            , "r",    2, 1],
[0x73, "SVID_REG_82H"                                , "r",    1, 1],
[0x74, "SLAVE_ADDR"                                  , "r",    1, 1],
[0x75, "MFR_CS_1_2"                                  , "r",    2, 1],
[0x76, "MFR_CS_3_4"                                  , "r",    2, 1],
[0x77, "MFR_CS_5_6"                                  , "r",    2, 1],
[0x7A, "STATUS_VOUT"                                 , "r",    1, 3],
[0x7B, "STATUS_IOUT"                                 , "r",    1, 3],
[0x7C, "STATUS_INPUT"                                , "r",    1, 1],
[0x88, "READ_VIN"                                    , "r",    2, 1],
[0x8B, "READ_VOUT"                                   , "r",    2, 3],
[0x8C, "READ_IOUT"                                   , "r",    2, 3],
[0x8D, "READ_TEMPERATURE"                            , "r",    2, 1],
[0x96, "READ_POUT"                                   , "r",    2, 3],
[0x97, "READ_PIN"                                    , "r",    2, 1],
[0xB8, "MFR_VIN_HYS"                                 , "r/w",  1, 1],
[0xBB, "MFR_1PHL"                                    , "r/w",  1, 1],
[0xBC, "MFR_PHASE_HYS"                               , "r/w",  1, 1],
[0xBD, "PROTOCOL_ID_RD_RC_TA, ENABLE_TO_SVID_RDY_VR" , "r/w",  2, 1],
[0xBE, "PS3_ PS4_EXIT_DELAY"                         , "r/w",  2, 3],
[0xBF, "VENDOR_ID_PRODUCT_ID"                        , "r/w",  2, 1],
[0xC0, "PRODUCT_REV_DATA"                            , "r/w",  2, 1],
[0xC1, "CODE_REV_PROTOCOL_RB_RA"                     , "r/w",  2, 1],
[0xC2, "DECAY_CFG_34H_06H"                           , "r/w",  2, 3],
[0xC3, "TOLERANCE_SR_FAST"                           , "r/w",  2, 3],
[0xC4, "MFR_VOUT_MAX_9BIT"                           , "r/w",  2, 3],
[0xC5, "IVID2_1_I_DEF"                               , "r/w",  2, 3],
[0xC6, "PIN_MAX_IVID3_I_DEF"                         , "r/w",  2, 3],
[0xCA, "MFR_PHASE_CFG"                               , "r/w",  1, 1],
[0xCB, "T_DC_DROPPH_V_LOWFS"                         , "r/w",  2, 1],
[0xCC, "DC_CTRL_ADP_CTRL"                            , "r/w",  2, 3],
[0xCD, "HF_PFM_SLP_DISCHG"                           , "r/w",  2, 3],
[0xCe, "MINOFF_BLANK_TIME"                           , "r/w",  2, 1],
[0xCF, "MFR_PFM_SET"                                 , "r/w",  2, 1],
[0xD0, "MFR_SLOPE_SR_6P"                             , "r/w",  2, 1],
[0xD1, "MFR_SLOPE_CNT_6P"                            , "r/w",  2, 1],
[0xD2, "MFR_SLOPE_SR_5P"                             , "r/w",  2, 1],
[0xD3, "MFR_SLOPE_CNT_5P"                            , "r/w",  2, 1],
[0xD4, "MFR_SLOPE_SR_4P"                             , "r/w",  2, 1],
[0xD5, "MFR_SLOPE_CNT_4P"                            , "r/w",  2, 1],
[0xD6, "MFR_SLOPE_SR_3P"                             , "r/w",  2, 1],
[0xD7, "MFR_SLOPE_CNT_3P"                            , "r/w",  2, 1],
[0xD8, "MFR_SLOPE_SR_2P"                             , "r/w",  2, 1],
[0xD9, "MFR_SLOPE_CNT_2P"                            , "r/w",  2, 1],
[0xDa, "MFR_SLOPE_SR_1P"                             , "r/w",  2, 1],
[0xDB, "MFR_SLOPE_CNT_1P"                            , "r/w",  2, 1],
[0xDC, "MFR_SLOPE_SR_DCM"                            , "r/w",  2, 1],
[0xDD, "MFR_SLOPE_CNT_DCM"                           , "r/w",  2, 1],
[0xDe, "MFR _TRIM_2_1_DCM"                           , "r/w",  2, 3],
[0xDF, "MFR _TRIM_5_4_3"                             , "r/w",  2, 1],
[0xE0, "MFR _TRIM_6"                                 , "r/w",  1, 1],
[0xE1, "SHUTLEVEL_ADDRPMBUS"                         , "r/w",  2, 1],
[0xE2, "MFR_CB_SATU_PI"                              , "r/w",  2, 2],
[0xE3, "VTRIM_STEP_VCAL_PI"                          , "r/w",  2, 3],
[0xE4, "MFR_VR_CONFIG"                               , "r/w",  2, 3],
[0xE5, "MFR_FS _VBOOT"                               , "r/w",  2, 3],
[0xE6, "MFR_ADDR_SVID"                               , "r/w",  2, 1],
[0xE7, "VFB_TRIM_DCLL"                               , "r/w",  2, 3],
[0xE8, "TEMPERATURE_GAIN_OFFSET"                     , "r/w",  2, 1],
[0xE9, "MFR_CUR_GAIN"                                , "r/w",  2, 3],
[0xEA, "MFR_CUR_OFFSET"                              , "r/w",  1, 3],
[0xEB, "MFR_CS_OFFSET1_2"                            , "r/w",  2, 1],
[0xEC, "MFR_CS_OFFSET3_4"                            , "r/w",  2, 1],
[0xED, "MFR_CS_OFFSET5_6"                            , "r/w",  2, 1],
[0xEE, "MFR_OCP_SET_LEVEL"                           , "r/w",  2, 3],
[0xEF, "OC_LIMIT_ICC_MAX"                            , "r/w",  2, 3],
[0xF0, "MFR_VOUT_CMPS_MAX"                           , "r/w",  1, 1],
[0xF1, "UVP_OVP_OCP _MODE"                           , "r/w",  2, 3],
[0xF2, "MFR_OTP_SET"                                 , "r/w",  2, 1],
[0xF3, "MFR_TEMP_MAX"                                , "r/w",  1, 1],
[0xF6, "MFR_FIXED_OVP_SET"                           , "r/w",  1, 3],
[0xF7, "MFR_OVP_UVP_SET"                             , "r/w",  2, 1],
[0xF9, "MFR_FILTER_SET"                              , "r/w",  2, 3],
[0xFA, "MFR_TRANS_FAST"                              , "r/w",  2, 3],
[0xFB, "MFR_EN_DLY"                                  , "r/w",  2, 3],
[0xFC, "MFR_IMON_SVID"                               , "r/w",  2, 3],
[0xFD, "MFR_ALT_SET"                                 , "r/w",  2, 3],
[0xFE, "CLEAR_EEPROM_FAULTS"                         , "send", 0, 3],
]






















































































