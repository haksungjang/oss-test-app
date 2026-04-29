# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# SPDX-License-Identifier: GPL-2.0-only
#
# NOTE: 이 파일은 ORT 라이선스 탐지 테스트용으로, 금지 라이선스(GPL-2.0)
#       헤더가 소스 파일에 포함되었을 때 정책 위반으로 감지되는지 검증한다.


def legacy_process(data: list) -> list:
    return sorted(set(data))
