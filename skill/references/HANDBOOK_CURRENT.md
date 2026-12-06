# Trading Expert 閱讀重點

Handbook 提交 93aff680e45238a14202aef0a09e45dbbc95db2b

選自本次同步有變更的文件。節選來自 Handbook，涉及數據、回測或研究結論時，請循連結核對原始來源。

- **方法** · [foundations/llm-agentic/rolecast.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/rolecast.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; ①RoleCast 用七類 LLM 智能體模擬機構調倉，經市場出清由聚合需求預測股價。②核心 trick 是不直接預測價格，而以 13F 持倉為監督訓練角色化智能體，用在策略逆向 KL 蒸餾銳化各機構行為，再通過供需出清映射為價格。③對「多智能體博弈＋生成式大模型」軸★，它把價格預測轉成可監督的行為模仿，繞開價格標籤稀疏與有效市場瓶頸。④標普 500 2014Q2 至 2024Q3 上，RoleCast MAPE 10.03%、最強基線 ChatTime MAPE 10.57，導讀稱 MAPE 降低 5.1%、sMAPE 降低 4.7%。
- **評測** · [foundations/portfolio-optimization/cvar-regret-dfl-spo.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/portfolio-optimization/cvar-regret-dfl-spo.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; 把 CVaR 的 Rockafellar–Uryasev 對偶表示加上 binary entropy 正則，導出 CVaR-of-regret 的平滑代理；其梯度經 Danskin 定理化簡為「原 DFL 損失的梯度 × 一個實例權重 λ&#95;i = σ(β(ℓ&#95;i/η − 1))」，於是只需在 minibatch 內按風險重加權，任何 SPO+ 類代理損失即可升級為風險厭惡版，推論仍是點預測 + 確定性求解。關鍵實證在異質長尾 knapsack 的 CVaR₀.₉ of regret：SPO+ 為 20.54 ± 5.11、RESTRO&#95;SPO+（exact η）為 8.18 ± 0.84，而 MSE 為 10.73 ± 1.50。
- **限制** · [foundations/llm-agentic/nolbert-calls-2023.md](https://github.com/sou350121/Trading-Handbook/blob/93aff680e45238a14202aef0a09e45dbbc95db2b/foundations/llm-agentic/nolbert-calls-2023.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; ①用僅以 1976–1995 年文本預訓練的 NoLBERT，在財報電話會上做兩階段對比學習適配，全程不讀 2023-12-31 之後的文本。②訊號來自電話會本身：分析師提問與管理層回答天然配對，同場其他回答作 hard negatives，損失為 symmetric InfoNCE + MLM（τ=0.05、λ=1）。③對時間軸的意義是：後視偏誤坐在 encoder 特徵裡，hold-out 測試期救不了，只有移動 encoder 的閱讀截止日能救。
