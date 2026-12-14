"""수면기록 분석 결과를 보여 주는 간단한 Tkinter 화면."""
import io
import tkinter as tk
from contextlib import redirect_stdout
from tkinter import messagebox, scrolledtext, ttk

import config
from main import 분석하고_출력하기, 정제, 읽기


def 결과_문자열(행들, 설정):
    """분석 요약과 분류별 통계를 화면에 표시할 문자열로 만든다."""
    남김, 버림 = 정제(행들, 설정)
    출력 = io.StringIO()
    with redirect_stdout(출력):
        분석하고_출력하기(남김, 설정)

    버림_요약 = " · ".join(
        "%s %d" % (이유, 개수) for 이유, 개수 in 버림.items()
    )
    return "\n".join(
        [
            "=== %s 분석 ===" % 설정["이름"],
            "읽은 행 수: %d" % len(행들),
            "분석할 행 수: %d" % len(남김),
            "버린 행 수: %d  (%s)" % (sum(버림.values()), 버림_요약),
            출력.getvalue().strip(),
        ]
    )


def 화면열기():
    """분석 버튼과 결과 표시 영역이 있는 화면을 연다."""
    설정 = config.설정()
    root = tk.Tk()
    root.title("%s 분석" % 설정["이름"])
    root.geometry("720x560")
    root.minsize(480, 360)

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill=tk.BOTH, expand=True)

    ttk.Label(
        frame,
        text="%s 분석" % 설정["이름"],
        font=("맑은 고딕", 16, "bold"),
    ).pack(anchor="w")
    ttk.Label(frame, text="버튼을 눌러 CSV 분석 결과를 확인하세요.").pack(
        anchor="w", pady=(4, 12)
    )

    def 분석하기():
        try:
            행들 = 읽기(설정["파일"])
        except FileNotFoundError as 오류:
            messagebox.showerror(
                "파일을 찾을 수 없습니다", str(오류), parent=root
            )
            return

        결과 = 결과_문자열(행들, 설정)
        결과창.configure(state=tk.NORMAL)
        결과창.delete("1.0", tk.END)
        결과창.insert(tk.END, 결과)
        결과창.configure(state=tk.DISABLED)

    ttk.Button(frame, text="분석하기", command=분석하기).pack(
        anchor="e", pady=(0, 12)
    )

    결과창 = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=20)
    결과창.pack(fill=tk.BOTH, expand=True)
    결과창.insert("1.0", "분석하기 버튼을 누르면 결과가 여기에 표시됩니다.")
    결과창.configure(state=tk.DISABLED)
    root.mainloop()


if __name__ == "__main__":
    화면열기()
