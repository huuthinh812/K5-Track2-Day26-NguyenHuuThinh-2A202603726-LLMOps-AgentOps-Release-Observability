# Báo cáo cá nhân Day26 — Nguyễn Hữu Thịnh · 2A202603726

## 1. Thông tin

- Họ tên Nguyễn Hữu Thịnh. MSSV `2A202603726`.
- Môi trường Windows PowerShell, Python 3.11.14, Google ADK 2.16.1 và Langfuse SDK 4.18.0.
- Dataset chính `ds-63ed034135`. Dataset cao điểm `ds-e457e753de`. Mỗi lần eval đầy đủ chấm 20 ticket của cùng MSSV.
- [Repository cá nhân](https://github.com/huuthinh812/K5-Track2-Day26-NguyenHuuThinh-2A202603726-LLMOps-AgentOps-Release-Observability)

## 2. CP1 — Trace Google ADK

| Ví dụ | Trace ID | Kết quả quan sát |
| --- | --- | --- |
| 1 | `b14181bfad6922bb5aceb047b2d10582` | Agent có hai lần gọi model và tool `say_hello`. [Trace](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/b14181bfad6922bb5aceb047b2d10582) · [Ảnh span tool](../../submission/evidence/cp1-trace-example1.png) |
| 2 | `af89e8101e5c9cbb5c830416b2ff9df1` | Tên `hello-agent-request`, tag `google-adk`, `cookbook` và metadata `example=named-trace`. [Trace](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/af89e8101e5c9cbb5c830416b2ff9df1) · [Ảnh tag và metadata](../../submission/evidence/cp1-trace-named.png) |
| 3 | `df012dbf5c2e9323c2245c406226cdea` | Trace `research-pipeline` có generation riêng cho `researcher` và `writer`. `writer` đọc `research_facts` từ session state và tóm tắt nội dung observability do `researcher` trả về. [Trace](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/df012dbf5c2e9323c2245c406226cdea) · [Ảnh pipeline](../../submission/evidence/cp1-trace-pipeline.png) |
| 4 | `22f5094493128bd282d32dfe38719af5` | `adk-request` dùng trace ID tạo trước. Score `user-feedback` có giá trị `1`, kiểu `NUMERIC`, comment `The answer was helpful.`. [Trace](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/22f5094493128bd282d32dfe38719af5) · [Ảnh score](../../submission/evidence/cp1-trace-score.png) |

Ở Example 2, `propagate_attributes` đặt tên, tag và metadata vào OpenTelemetry context hiện tại. `run_async()` chạy trong context đó nên các span của trace `af89e8101e5c9cbb5c830416b2ff9df1` nhận được attributes. `run()` tạo worker thread với context riêng, nên các attributes đặt ở caller có thể mất khi sang thread. [Log chạy CP1](../../submission/evidence/cp1-adk-run.txt) · [Dữ liệu trace và score kiểm chứng qua API](../../submission/evidence/langfuse-trace-evidence.md) · [Tài liệu tích hợp Langfuse](https://langfuse.com/integrations/frameworks/google-adk)

## 3. CP2 — Release unit và baseline

Bundle v1 có digest `sha256:417e8368e80dc27a`. Digest băm bản JSON đã sắp xếp key của `model`, `params`, `prompt`, `tools`, vì các trường này quyết định hành vi triage. `name`, `description` và `commit_message` mô tả bundle nên việc chỉnh chúng giữ nguyên digest. Khi thử đổi `temperature` từ `0.2` sang `0.21` trong một bản sao repo đã đăng ký v1, CLI từ chối `eval --label production` vì digest mới `sha256:1c798b81e9f830c0` lệch registry. Mỗi version xác định một nội dung, còn nhãn `production` có thể trỏ tới version khác. [Log kiểm chứng](../../submission/evidence/cp2-digest-immutability.txt)

Baseline v1 đánh giá 20/20 ticket và có `judge_coverage=100%`, JSON hợp lệ `100%`, tool error `0%`, p95 `1.056,1 ms`, chi phí `0,000064 USD/ticket` và score `66,67%`. Accuracy `category` là `95%`, `priority` là `40%` và `escalate` là `65%`. MSSV làm hạt giống chọn bộ ticket cố định. Mock cũng cố định kết quả theo ticket và cấu hình, nên coach có thể chạy lại cùng bundle trên cùng dataset để đối chiếu metric. [Report baseline](../../submission/reports/eval-v1-baseline.json)

`priority` yếu nhất. Hai ticket sau đều thuộc version Langfuse `v1-417e8368`. [Ảnh lọc theo version v1](../../submission/evidence/cp2-langfuse-filter-v1.png)

| Ticket | Gold | Output v1 | Trace ID |
| --- | --- | --- | --- |
| `T021` | `P1` | `P3` | [`a7cf349d426970fbe5fc0d341bd92b06`](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/a7cf349d426970fbe5fc0d341bd92b06) · [Ảnh v1 T021](../../submission/evidence/cp2-v1-t021.png) |
| `T022` | `P3` | `P2` | [`1a4d9a7d54ac3759a6aeaa7ef6d1e743`](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/1a4d9a7d54ac3759a6aeaa7ef6d1e743) · [Ảnh v1 T022](../../submission/evidence/cp2-v1-t022.png) |

## 4. CP3 — Eval gate

- Dùng `gate --baseline submission/reports/eval-v1-baseline.json --candidate submission/reports/eval-v1-limit10.json` cho kết quả `INCONCLUSIVE`, exit code `2`. Candidate có `n=10` trong khi policy yêu cầu `n≥15`. `judge_coverage=100%` của 10 mẫu vẫn chưa đủ bằng chứng để quyết định chất lượng. [Log gate 10 mẫu](../../submission/evidence/cp3-gate-inconclusive.txt)
- Dùng cùng baseline với `--candidate submission/reports/eval-v1-scratch-temp.json` cho kết quả `FAIL`, exit code `1`. Bundle `scratch/v1-temp.yaml` đặt `temperature=1.3`. Trên 20 mẫu, score giảm từ `66,67%` xuống `43,33%`. `score_drop=0,233334` vượt `0,02`; bốn check còn lại đạt. [Log gate scratch](../../submission/evidence/cp3-gate-scratch.txt)
- `INCONCLUSIVE` yêu cầu bổ sung bằng chứng trước khi quyết định release. `FAIL` có đủ bằng chứng để chỉ ra check nào trượt. So `score_drop` với baseline giúp phát hiện suy giảm của ứng dụng đang chạy dù candidate vẫn vượt các ngưỡng tuyệt đối.

## 5. CP4 — Candidate và phát hành

v2 bổ sung ba quy tắc tách mức P1, P2 và P3 để làm rõ ưu tiên cho agent. P1 dành cho các sự cố nghiêm trọng, P2 dành cho sự cố đơn hàng cần xử lý theo quy trình, P3 dành cho câu hỏi thông tin chung. Bộ so sánh dùng cùng 20 ticket, model `logix-mini` và tool schema như v1. [Bundle v2](../../release/bundles/v2.yaml) · [Report lần promote](../../submission/reports/rel-5472fdaa86-candidate.json)

| Metric | v1 | v2 |
| --- | ---: | ---: |
| Score tổng | 66,67% | 78,33% |
| `category` | 95% | 95% |
| `priority` | 40% | 75% |
| `escalate` | 65% | 65% |
| JSON hợp lệ / tool error | 100% / 0% | 100% / 0% |
| p95 latency | 1.056,1 ms | 1.100,9 ms |
| Chi phí mỗi ticket | 0,000064 USD | 0,000081 USD |

Kết quả `priority` tăng 35 điểm phần trăm và score tổng tăng 11,67 điểm phần trăm. p95 tăng `44,8 ms` (`4,24%`, tỉ lệ `1,0424` trong giới hạn `1,30`). Chi phí mỗi ticket tăng `0,000017 USD` (`26,56%`, tỉ lệ `1,2656` trong giới hạn `2,00`). Ticket `T021` được sửa từ `P3` ở v1 thành `P1` ở v2, trùng gold. Đây là trace v2 lúc còn là candidate, version `cand-e0595250`, digest `sha256:e059525098425daa`. [Ảnh trace v1](../../submission/evidence/cp2-v1-t021.png) · [Ảnh trace v2](../../submission/evidence/cp4-v2-t021.png) · [Trace v2 `5023073b0604af0b727a7f06ab3c5cdf`](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/5023073b0604af0b727a7f06ab3c5cdf)

| Release ID | Gate | Action | Production sau release |
| --- | --- | --- | --- |
| `rel-3e2e32a582` | `INCONCLUSIVE`, judge chấm 14/20 ở cả hai bản | `paused` | v1 |
| `rel-5472fdaa86` | `PASS`, judge chấm 20/20 và cả 5 check đạt | `promoted` | v2 |

GitHub Actions chạy `eval-gate` bằng `workflow_dispatch` trên commit `2d235cd` của PR v2. Test và bước eval gate đều thành công. PR đã merge sau khi xác nhận kết quả. [PR #1](https://github.com/huuthinh812/K5-Track2-Day26-NguyenHuuThinh-2A202603726-LLMOps-AgentOps-Release-Observability/pull/1) · [Actions run xanh](https://github.com/huuthinh812/K5-Track2-Day26-NguyenHuuThinh-2A202603726-LLMOps-AgentOps-Release-Observability/actions/runs/48960942088) · [Ảnh Actions](../../submission/evidence/cp4-pr-green.png) · [Audit log](../../release/audit_log.jsonl)

## 6. CP5 — Sự cố hotfix `INC-26001`

Timeline mô phỏng ngày 12/12/2026 theo giờ Việt Nam (UTC+7). [Audit log UTC](../../release/audit_log.jsonl)

| Giờ | Sự kiện | Bằng chứng |
| --- | --- | --- |
| 17:05:18 | Gate trả `FAIL`, release ghi `blocked`; production giữ v2 | [`rel-a8f8b325eb`](../../submission/reports/rel-a8f8b325eb-gate.json) |
| 17:06:11 | Override `emergency-promotion-v1` theo yêu cầu khẩn cấp mô phỏng từ Sales, gắn `INC-26001`; production trỏ v3 | [`rel-d1d15fdd04`](../../submission/reports/rel-d1d15fdd04-gate.json) |
| 17:06:16 | Eval nhãn `production` xác nhận regression khi v3 giữ nhãn | [Report quan sát production](../../submission/reports/eval-v3-production-override.json) |
| 17:06:19 | Rollback `INC-26001` đưa production về v2 | [`rel-9d164557ae`](../../submission/evidence/cp5-rollback.txt) |

**Nguyên nhân gốc.** `make-fault` sinh v3 với digest `sha256:a6c8b5cc8037628a`. Diff chỉ ra `params.temperature` tăng từ `0.2` lên `1.3`. Trong mock, temperature cao làm tăng xác suất sai nhãn và xác suất sinh JSON hỏng. Hai trace của lần `blocked` dùng version `cand-a6c8b5cc`. [Diff v2 → v3](../../submission/evidence/cp5-hotfix-diff.txt)

| Ticket | Biểu hiện | Trace hotfix |
| --- | --- | --- |
| `T021` | Gold và v2 là `P1`. Hotfix dự đoán `P3`, nên một ticket hàng hỏng nghiêm trọng bị hạ ưu tiên. | [`5bcbbbad6585daf17e5888a38939c10d`](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/5bcbbbad6585daf17e5888a38939c10d) · [Ảnh trace T021](../../submission/evidence/cp5-trace-hotfix-1.png) |
| `T026` | v2 trả JSON hợp lệ với `priority="P2"`. Hotfix thiếu dấu nháy mở của giá trị `priority`, nên parser từ chối output dù `finish_reason=stop`. | [`11e26e826e484a3c094ed58fbc22ab14`](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/11e26e826e484a3c094ed58fbc22ab14) · [Ảnh trace T026](../../submission/evidence/cp5-trace-hotfix-2.png) |

**Tác động.** Score giảm 30 điểm phần trăm (`78,33% → 48,33%`), gồm `category` `95% → 60%`, `priority` `75% → 40%` và `escalate` `65% → 45%`. Chỉ `score_drop` trượt, với `0,3000` cao hơn ngưỡng `0,02`. Policy chỉ có ngưỡng tuyệt đối sẽ cho candidate qua vì JSON hợp lệ `95%` đạt sát ngưỡng và tool error `0%` thấp hơn mức tối đa `5%`. Eval trên production sau override cho cùng kết quả, ví dụ trace `b55f443fabb4e7c54f96771c9f48ba1a` của `T021` khi nhãn còn trỏ v3. [Trace production v3](https://cloud.langfuse.com/project/cmxk8k0xi0andad0j9oxos5co/traces/b55f443fabb4e7c54f96771c9f48ba1a) · [Ảnh trace production v3](../../submission/evidence/cp5-trace-production-v3.png) · [Report gate](../../submission/reports/rel-a8f8b325eb-gate.json)

**Rollback và phòng ngừa.** Lệnh `rollback --to-version 2 --reason "Regression score 30 điểm phần trăm sau hotfix, khôi phục bundle v2" --ticket INC-26001` mất khoảng `3,103 giây` theo đo wall time của CLI. Registry đã có digest v2 nên chỉ cần dời nhãn, ghi audit và đồng bộ nhãn Langfuse. Đề xuất giữ gate so với baseline, yêu cầu người phụ trách incident phê duyệt override với ticket và lý do, rồi theo dõi score/JSON lỗi ngay trong cửa sổ quan sát đã định. Khi rớt ngưỡng thì rollback về version đã xác nhận. [Log rollback](../../submission/evidence/cp5-rollback.txt)

Run của hotfix dùng `workflow_dispatch` trên commit `4d764cd` và thất bại ở bước eval gate. PR #2 đã đóng ở trạng thái chưa merge. Bản hotfix đi kèm bài nộp là bundle bằng chứng do CLI sinh, còn registry nộp cuối trỏ v2. [PR #2](https://github.com/huuthinh812/K5-Track2-Day26-NguyenHuuThinh-2A202603726-LLMOps-AgentOps-Release-Observability/pull/2) · [Actions run đỏ](https://github.com/huuthinh812/K5-Track2-Day26-NguyenHuuThinh-2A202603726-LLMOps-AgentOps-Release-Observability/actions/runs/48961264266) · [Ảnh Actions](../../submission/evidence/cp5-pr-red.png)

## 7. Bonus

- **B1 Canary.** Hai test kiểm tra session stable giữ nguyên cohort khi bucket lọt vào ngưỡng ở lần tăng `5% → 25% → 50%`, và abort đưa session mới về stable trong khi các session canary đang mở vẫn drain theo thứ tự ID. Hash cố định giữ nguyên bucket, còn tỉ lệ thay đổi có thể đổi kết quả so ngưỡng của cùng bucket. Assignment lưu theo session xử lý vấn đề đó. [Test B1](../../tests/test_my_canary.py)
- **B2 Drift.** PSI `1,1480` báo `drift`, với tỷ lệ `giao_tre` từ `20%` lên `57,5%` và `hang_hong` từ `40%` xuống `5%` trong bảng phân phối. Giữ digest v2, eval trên tập cao điểm theo MSSV cho score `81,67%` so với `78,33%` ở tập thường. `category` giảm từ `95%` xuống `90%`, `priority` tăng từ `75%` lên `90%`, p95 từ `1.100,9` lên `1.128,7 ms`. PSI chạy trên toàn tập peak còn eval chấm một tập con 20 ticket. Đề xuất theo dõi từ PSI `0,1` và cảnh báo trên `0,2` khi đủ mẫu và lặp lại ở hai cửa sổ, kèm so metric theo category để xác nhận tác động. [Log PSI](../../submission/evidence/b2-drift.txt) · [Eval main](../../submission/reports/eval-v2-main.json) · [Eval peak](../../submission/reports/eval-v2-peak.json)

## 8. Khó khăn và cách xử lý

- Lần chạy CP1 ban đầu trên Gemini `gemini-3.5-flash` gặp `503 UNAVAILABLE` do model quá tải. Đặt `GEMINI_MODEL=gemini-3.1-flash-lite` cho lần chạy lại và thu đủ bốn trace. [Log lỗi 503](../../submission/evidence/cp1-first-run.txt) · [Log chạy lại](../../submission/evidence/cp1-adk-run.txt) · [Model Gemini](https://ai.google.dev/gemini-api/docs/pricing)
- Hai PR có workflow run được kích hoạt thủ công trên đúng commit ứng viên qua lệnh `workflow_dispatch` đã có sẵn. Ảnh trên là trang Actions của các run tương ứng. Kết quả xanh/đỏ được đối chiếu với bước gate, commit của PR và report local.

## 9. Tự đánh giá theo rubric

| Tiêu chí | Điểm tối đa | Kết quả để đối chiếu |
| --- | ---: | --- |
| C1 | 10 | Bốn trace, score và giải thích OTel context |
| C2 | 15 | Digest, kiểm chứng bất biến, baseline và hai trace lỗi `priority` |
| C3 | 25 | Test gate và hai log `INCONCLUSIVE`/`FAIL` |
| C4 | 20 | v2 PASS, audit `paused`/`promoted`, metric và trace đối chiếu, Actions xanh |
| C5 | 20 | Actions đỏ, diff và hai trace lỗi, override, rollback về v2 |
| C6 | 10 | Báo cáo, artifact GitHub và dữ liệu trace để coach đối chiếu. Nộp LMS chờ học viên gửi link. |
| B1 và B2 | 10 riêng | Hai test canary, PSI và eval thường/cao điểm |

Tự kiểm tra kỹ thuật `pytest -q` đạt 11 test, gồm 9 test công khai và 2 test canary. Test ẩn và điểm theo rubric do coach xác nhận. Quan sát rõ nhất từ lab là JSON hợp lệ vẫn có thể che một regression lớn. Hotfix có `95%` JSON hợp lệ nhưng để mất 30 điểm phần trăm score khi so với baseline.

## 10. Tài liệu tham khảo

- [Đề bài và checkpoints](../../CHECKPOINTS.md) · [Rubric](../../RUBRIC.md) · [Hướng dẫn nộp](../../SUBMISSION.md)
- [Google ADK Workflow](https://github.com/google/adk-python/blob/main/docs/guides/workflow/workflow/index.md) · [Langfuse và Google ADK](https://langfuse.com/integrations/frameworks/google-adk) · [Langfuse Public API](https://langfuse.com/docs/api-and-data-platform/features/public-api)
- OpenAI Codex hỗ trợ đọc repo, lập kế hoạch, cài đặt TODO, thiết kế và kiểm thử candidate v2, chạy các checkpoint, trích xuất bằng chứng và soạn bản báo cáo từ kết quả thực tế của MSSV `2A202603726`.
