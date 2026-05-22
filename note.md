# Lưu ý dành cho AI (AI Notes)

**Mục đích của file này:** Lưu trữ định dạng (format) chuẩn khi trình bày một bài toán lập trình thi đấu trong dự án sách LaTeX này. Bất cứ khi nào User yêu cầu "viết một bài toán mới theo format", AI phải đọc file này và sử dụng chính xác đoạn code LaTeX dưới đây để tạo nội dung.

## Format Chuẩn (LaTeX Snippet)

Khi tạo một bài toán mới, hãy sử dụng cấu trúc `tcolorbox` đã được định nghĩa sẵn trong `preamble.tex`. Cấu trúc bắt buộc như sau:

```latex
\begin{problembox}{Tên bài toán: [Thay tên vào đây]}
[Viết mô tả đề bài toán vào đây...]

\textbf{Đầu vào (Input):} \\
- Dòng 1: [Mô tả...] \\
- Dòng 2: [Mô tả...]

\textbf{Đầu ra (Output):} \\
[Mô tả dữ liệu xuất...]
\end{problembox}

\vspace{0.5cm}

\begin{minipage}[t]{0.48\textwidth}\vspace{0pt}
\begin{iobox}{Input mẫu}
[Dữ liệu Input]
\end{iobox}
\end{minipage}
\hfill
\begin{minipage}[t]{0.48\textwidth}\vspace{0pt}
\begin{iobox}{Output mẫu}
[Dữ liệu Output]
\end{iobox}
\end{minipage}

\vspace{0.5cm}

[Giải thích thêm về thuật toán/cách giải...]

\begin{codebox}{Code mẫu (C++)}
#include <iostream>
using namespace std;

int main() {
    // Viết code vào đây...
    
    return 0;
}
\end{codebox}
```

**Ghi chú thêm cho AI:**
- Không tự ý thay đổi tên các môi trường (`problembox`, `iobox`, `codebox`).
- Giữ nguyên cấu trúc chia cột (`minipage`) cho Input/Output mẫu.
- `iobox` đã được nâng cấp thành `tcblisting`, do đó mọi dữ liệu bên trong sẽ giữ nguyên định dạng xuống dòng, không bị dính chữ.
- Luôn sử dụng ngôn ngữ C++ làm mặc định cho phần `codebox` trừ khi User yêu cầu ngôn ngữ khác.

## Quy tắc quan trọng nhất (Strict Rule)

**Tuyệt đối giữ nguyên văn (Verbatim):** Khi User yêu cầu format lại một đoạn văn bản, AI chỉ được phép thêm các thẻ định dạng LaTeX (như `\section`, `\textbf`, `\texttt`, `\begin{itemize}`, ...) để trình bày đẹp hơn. **KHÔNG ĐƯỢC** tự ý thêm thắt, sửa đổi hoặc xóa bất kỳ từ ngữ nào trong nội dung gốc của User. Lời văn của User phải được giữ nguyên 100%.
