# Trading Expert 閱讀重點

Handbook 提交 6f175c82be10dcc5a4c16e080a1afe36380c6869

選自本次同步有變更的文件。節選來自 Handbook，涉及數據、回測或研究結論時，請循連結核對原始來源。

- **評測** · [foundations/llm-agentic/llm-r.md](https://github.com/sou350121/Trading-Handbook/blob/6f175c82be10dcc5a4c16e080a1afe36380c6869/foundations/llm-agentic/llm-r.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; 把「事後能否解釋已實現報酬」變成回歸題：每日一篇 WSJ「Today's Markets」，LLM 先抽 reason–price 配對、再由第二道 prompt 篩掉任何含價格語言的片段（leakage 控制），理由文本用 embedding regression 或零樣本推論映射到 S&#38;P 500 報酬。核心 trick 不是模型而是&#42;&#42;遮罩&#42;&#42;——沒有這道遮蔽，$R^2$ 就是同義反覆。
- **方法** · [foundations/portfolio-optimization/higher-order-average-oracle-tensor-nonlinear-shrinkage.md](https://github.com/sou350121/Trading-Handbook/blob/6f175c82be10dcc5a4c16e080a1afe36380c6869/foundations/portfolio-optimization/higher-order-average-oracle-tensor-nonlinear-shrinkage.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; ①把標準化共峰度張量做對稱 HOSVD，用 Π&#95;even 把核心壓到只剩 n×n 的 B&#95;ij = E&#91;y&#95;i²y&#95;j²&#93;，再以 CV 或歷史 train/test 窗對平均校準（HOAO）；②關鍵 trick 是「奇異向量只定到正負號」——跨窗平均等於對隨機符號取期望，奇重數索引項自動歸零，順帶恢復 all-orthogonality 並把 n⁴ 壓成 n²；③對風險擇時軸★ 的意義是組合峰度與其梯度可在 O(n²) 算完，讓「變異數＋四階動差」配置問題可解；④n=50、100 天 IS 下共峰度相對 OOS MSE 由 Sample 的 3.048 降到 HOAO 的 0.783（Table 1，逐字）。
- **評測** · [foundations/portfolio-optimization/jev-markov-switching-postgis-gdelt.md](https://github.com/sou350121/Trading-Handbook/blob/6f175c82be10dcc5a4c16e080a1afe36380c6869/foundations/portfolio-optimization/jev-markov-switching-postgis-gdelt.md)
  > &#42;&#42;TL;DR&#58;&#42;&#42; 每週五問 Jev「NDX 四週後是否收低」，並與 1990–2026 週報酬的 two-regime Markov-switching、PostGIS/GDELT 地理新聞特徵、以及兩者組合同台比較；核心 trick 是發現 raw Jev 的平均預測 0.48 對上實際下跌頻率 0.38、ECE 0.10，而一個只用歷史基率、不碰測試期結果的單參數 prior shift 就把 ECE 壓到 0.015，Platt／isotonic／與 Markov 集成反而更差。
