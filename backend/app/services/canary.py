"""兼容性别名：金丝雀影子道的实现位于 app.modules.金丝雀影子道。"""
from app.modules.金丝雀影子道 import *  # noqa: F401,F403
from app.modules import 金丝雀影子道 as _核心  # noqa: F401

for _n in dir(_核心):
    if not _n.startswith("_"):
        globals()[_n] = getattr(_核心, _n)
