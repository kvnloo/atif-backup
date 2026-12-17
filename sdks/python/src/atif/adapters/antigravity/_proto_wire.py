# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Compatibility re-export of shared pure-Python protobuf wire helpers."""

from __future__ import annotations

from atif.adapters._common._proto_wire import (
    MAX_PROTO_DEPTH,
    WIRE_END_GROUP,
    WIRE_FIXED32,
    WIRE_FIXED64,
    WIRE_LEN,
    WIRE_START_GROUP,
    WIRE_VARINT,
    decode_proto_fields,
    decode_str,
    is_dir_no_symlink,
    iter_fields,
    read_varint,
    regular_file_stat,
    skip_field,
    skip_group,
    to_signed_i64,
)

__all__ = [
    "MAX_PROTO_DEPTH",
    "WIRE_END_GROUP",
    "WIRE_FIXED32",
    "WIRE_FIXED64",
    "WIRE_LEN",
    "WIRE_START_GROUP",
    "WIRE_VARINT",
    "decode_proto_fields",
    "decode_str",
    "is_dir_no_symlink",
    "iter_fields",
    "read_varint",
    "regular_file_stat",
    "skip_field",
    "skip_group",
    "to_signed_i64",
]
