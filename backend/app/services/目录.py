from app.db import 连接
from app.modules import 金丝雀影子道 as 雀道


def 总览() -> dict:
    雀道.ensure()
    conn = 连接()
    try:
        def c(sql: str, *a) -> int:
            return conn.execute(sql, a).fetchone()[0]

        return {
            "开关版本": c("SELECT COUNT(*) FROM 开关版本"),
            "分桶规": c("SELECT COUNT(*) FROM 分桶规 WHERE 状态='生效'"),
            "下发票": c("SELECT COUNT(*) FROM 下发票"),
            # 正式已下发只数正式下发票；影子票在独立表，天然不计入。
            "已下发": c("SELECT COUNT(*) FROM 下发票 WHERE 状态='已下发'"),
            "正式已下发": c("SELECT COUNT(*) FROM 下发票 WHERE 状态='已下发'"),
            "回读证": c("SELECT COUNT(*) FROM 回读证"),
            # 主读口径：确认回读只数正式道；影子确认单列，绝不并入正式确认。
            "确认回读": c(
                "SELECT COUNT(*) FROM 回读证 WHERE 结果='确认' AND COALESCE(道,'正式')='正式'"
            ),
            "正式确认回读": c(
                "SELECT COUNT(*) FROM 回读证 WHERE 结果='确认' AND COALESCE(道,'正式')='正式'"
            ),
            "影子确认回读": c(
                "SELECT COUNT(*) FROM 回读证 WHERE 结果='确认' AND 道='影子'"
            ),
            "命运条": c("SELECT COUNT(*) FROM 命运账"),
            "金丝雀试跑": c("SELECT COUNT(*) FROM 金丝雀试跑"),
            "影子票": c("SELECT COUNT(*) FROM 金丝雀影子票"),
            "串票旁置": c("SELECT COUNT(*) FROM 金丝雀旁置"),
            "最近贯验通过": bool(
                (conn.execute(
                    "SELECT 是否通过 FROM 轨贯验 ORDER BY 编号 DESC LIMIT 1"
                ).fetchone() or [0])[0]
            ),
        }
    finally:
        conn.close()
