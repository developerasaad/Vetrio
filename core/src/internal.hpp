// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#pragma once
#include "vetrio/vetrio.h"
#include <opencv2/core.hpp>
namespace vetrio {
struct Failure {
    int status;
};
constexpr unsigned max_size = 2048;
cv::Mat decode(const vetrio_source &source, unsigned size);
} // namespace vetrio
