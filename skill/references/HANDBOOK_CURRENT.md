# Trading Expert 閱讀重點

Handbook 提交 93aff680e45238a14202aef0a09e45dbbc95db2b

選自本次同步有變更的文件。節選來自 Handbook，涉及數據、回測或研究結論時，請循連結核對原始來源。

- **方法** · [foundations/llm-agentic/rolecast.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md)
  - [摘要](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md#L16)　標普 500 2014Q2 至 2024Q3 上，RoleCast MAPE 10.03%、最強基線 ChatTime MAPE 10.57，導讀稱 MAPE 降低 5.1%、sMAPE 降低 4.7%。
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md#L85)　市場／頻率：標普 500 成分股，季度樣本，2014Q2 至 2024Q3。
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md#L89)　樣本外與容量假設：所讀文本未見明確 train/validation/test 時間劃分；僅稱在驗證集上評估候選角色。容量、交易成本、滑點假設未披露。圖表／附件待核。
  - [限制](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md#L127)　容量與成本（推斷）：季度頻率、標普 500 大盤股，未討論交易成本、滑點、容量；預測價格誤差不是可交易收益。

- **評測** · [foundations/portfolio-optimization/cvar-regret-dfl-spo.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md)
  - [摘要](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md#L16)　把 CVaR 的 Rockafellar–Uryasev 對偶表示加上 binary entropy 正則，導出 CVaR-of-regret 的平滑代理；其梯度經 Danskin 定理化簡為「原 DFL 損失的梯度 × 一個實例權重 λ&#95;i = σ(β(ℓ&#95;i/η − 1))」，於是只需在 minibatch 內按風險重加權，任何 SPO+ 類代理損失即可升級為風險厭惡版，推論仍是點預測 + 確定性求解。關鍵實證在異質長尾 knapsack 的 CVaR₀.₉ of regret：SPO+ 為 20.54 ± 5.11、RESTRO&#95;SPO+（exact η）為 8.18 ± 0.84，而 MSE 為 10.73 ± 1.50。★落在 alpha=組合執行優化軸：它改的是決策品質的尾部統計，而非預測精度。
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md#L116)　資料來源 &#124; 三個 CO 問題（shortest path、knapsack、portfolio）建立在 PyEPO（Tang and Khalil 2023）合成生成器上並加以修改；另加一個來自 DFL 文獻的 energy-aware scheduling 基準（Mandi et al. 2024），10 tasks
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md#L118)　樣本規模（僅 PyEPO 三問題） &#124; portfolio、shortest path、knapsack 每問題 800 training instances / 200 validation instances / 1000 test instances；測試 CVaR 對 1000 個 regret 值取 α=0.9；5 random seeds，每種子獨立生成訓練與測試實例
  - [限制](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md#L177)　§5：本文只考慮 CO 問題目標參數的不確定性；約束參數的不確定性更難（同時影響可行性與最優性），列為未來工作。

- **限制** · [foundations/llm-agentic/nolbert-calls-2023.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md)
  - [摘要](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md#L17)　主測 20,323 場、254,575 題 within-call answer retrieval，released model Top-1 78.0%、chance 8.0%、零樣本 NoLBERT 26.3%；但同配方 150 分鐘下 NoLBERT 是四個 encoder 中最差的 67.0%（FinBERT 74.7%），領先來自約 13 GPU-hours 的分階段長訓練。
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md#L92)　Stage 2 適配 &#124; US calls, up to 31 Dec 2023 &#124; 196,569 calls、3,052,636 exchanges、785,924 passages
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md#L93)　驗證（released model 選模） &#124; 300 US calls from 2024 &#124; 3,763 questions
  - [條件](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md#L94)　主測試 &#124; Every US call from Jan 2025 to Oct 2026，with at least three exchanges &#124; 20,323 calls、254,575 questions（2025：11,183；2026：9,140）
  - [限制](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md#L149)　§6：answer retrieval 衡量閱讀，不測經濟結果；volatility 或 call 後 return 的增益 is not tested here。
