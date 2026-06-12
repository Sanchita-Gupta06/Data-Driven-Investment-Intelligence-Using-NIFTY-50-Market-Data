import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import warnings
import os

warnings.filterwarnings("ignore")

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="MarketSphere AI",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CUSTOM THEME
# ==========================================================

st.markdown("""
<style>

.stApp{
    background-color:#0B1220;
    color:white;
}

[data-testid="stSidebar"]{
    background-color:#111827;
}

.main-title{
    font-size:3rem;
    font-weight:700;
    color:#E5E7EB;
}

.hero-subtitle{
    color:#9CA3AF;
    font-size:1rem;
}

.kpi-card{
    background:linear-gradient(
        135deg,
        #111827,
        #1F2937
    );
    padding:18px;
    border-radius:18px;
    border:1px solid #374151;
}

.section-title{
    color:#F3F4F6;
    font-size:1.6rem;
    font-weight:600;
    margin-top:20px;
}

.insight-card{
    background:#111827;
    padding:18px;
    border-radius:16px;
    border-left:5px solid #8B5CF6;
}

.metric-container{
    background:#111827;
    padding:10px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# DATA LOADERS
# ==========================================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/all_stocks_featured.csv"
    )
    df["Date"] = pd.to_datetime(df["Date"])
    return df


@st.cache_data
def load_risk():
    return pd.read_csv(
        "data/processed/risk_metrics.csv",
        index_col=0
    )


@st.cache_data
def load_portfolio():
    return pd.read_csv(
        "data/processed/portfolio_weights.csv"
    )


@st.cache_data
def load_predictions():
    return pd.read_csv(
        "data/processed/hdfcbank_predictions.csv"
    )


@st.cache_data
def load_metadata():
    return pd.read_csv(
        "data/raw/stocks/stock_metadata.csv"
    )


# ==========================================================
# LOAD DATA
# ==========================================================

df = load_data()
risk_df = load_risk()
portfolio_df = load_portfolio()
metadata = load_metadata()

close_prices = df.pivot_table(
    index="Date",
    columns="Symbol",
    values="Close"
)

close_prices = close_prices.dropna(
    axis=1,
    thresh=int(len(close_prices) * 0.8)
)

close_prices = close_prices.ffill()

returns = close_prices.pct_change().dropna()

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.markdown("#  MarketSphere")

st.sidebar.markdown(
    "Advanced Investment Research Platform"
)

workspace = st.sidebar.selectbox(
    "Workspace",
    [
        "Wealth Studio",
        "Risk Observatory",
        "AI Forecast Lab",
        "Intelligence Hub",
        "Command Center",
        "Market Pulse",
        "Equity Lab"
    ]
)

st.sidebar.markdown("---")

st.sidebar.metric(
    "Companies",
    df["Symbol"].nunique()
)

st.sidebar.metric(
    "History",
    "21 Years"
)

st.sidebar.metric(
    "Trading Days",
    "2,099"
)

# ==========================================================
# HELPER CALCULATIONS
# ==========================================================

stock_returns = {}

for sym in close_prices.columns:

    prices = close_prices[sym].dropna()

    if len(prices) > 100:

        stock_returns[sym] = (
            prices.iloc[-1]
            /
            prices.iloc[0]
            - 1
        ) * 100

ret_series = pd.Series(stock_returns)

best_stock = ret_series.idxmax()
best_return = ret_series.max()

df["Year"] = df["Date"].dt.year

yearly_market = (
    df.groupby("Year")["Close"]
    .mean()
)

# ==========================================================
# COMMAND CENTER
# ==========================================================

if workspace == "Command Center":

    st.markdown(
        """
        <div class='main-title'>
        MarketSphere AI
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class='hero-subtitle'>
        Institutional-grade equity analytics,
        portfolio intelligence and predictive insights
        for NIFTY-50 securities.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")

    # ==========================================
    # KPI STRIP
    # ==========================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Tracked Equities",
            df["Symbol"].nunique()
        )

    with c2:
        st.metric(
            "Historical Coverage",
            "2000-2021"
        )

    with c3:
        st.metric(
            "Sessions",
            "2,099"
        )

    with c4:
        st.metric(
            "Highest Return",
            best_stock,
            f"{best_return:.0f}%"
        )

    st.markdown("---")

    # ==========================================
    # MARKET SNAPSHOTS
    # ==========================================

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("Market Expansion Timeline")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=yearly_market.index,
                y=yearly_market.values,
                mode="lines",
                fill="tozeroy",
                line=dict(
                    color="#06B6D4",
                    width=4
                )
            )
        )

        fig.add_vline(
            x=2008,
            line_dash="dash",
            line_color="red"
        )

        fig.add_vline(
            x=2020,
            line_dash="dash",
            line_color="orange"
        )

        fig.update_layout(
            height=450,
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.subheader("Sector Footprint")

        sector_counts = (
            metadata["Industry"]
            .value_counts()
            .reset_index()
        )

        fig = px.treemap(
            sector_counts,
            path=["Industry"],
            values="count"
            if "count" in sector_counts.columns
            else sector_counts.columns[1]
        )

        fig.update_layout(
            height=450,
            paper_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ==========================================
    # PERFORMANCE LEADERS
    # ==========================================

    st.markdown("---")

    st.subheader(
        "Long-Term Wealth Creators"
    )

    leaders = (
        ret_series
        .sort_values(ascending=False)
        .head(15)
    )

    fig = px.bar(
        x=leaders.values,
        y=leaders.index,
        orientation="h",
        color=leaders.values,
        color_continuous_scale="plasma"
    )

    fig.update_layout(
        height=500,
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    a, b, c = st.columns(3)

    with a:
        st.info(
            """
            Financial Services remains the
            most represented sector within
            the NIFTY universe.
            """
        )

    with b:
        st.warning(
            """
            2008 and 2020 remain the
            most significant drawdown
            periods in the dataset.
            """
        )

    with c:

        growth = (
            (
                yearly_market.iloc[-1]
                /
                yearly_market.iloc[0]
            ) - 1
        ) * 100

        st.success(
            f"""
            Average market prices grew
            approximately {growth:.0f}%
            over the full study period.
            """
        )

# ==========================================================
# MARKET PULSE
# ==========================================================

elif workspace == "Market Pulse":

    st.title("📊 Market Pulse")

    st.caption(
        "Interactive equity diagnostics"
    )

    st.markdown("---")

    left, center, right = st.columns([1,1,1])

    with left:
        symbol = st.selectbox(
            "Company",
            sorted(df["Symbol"].unique())
        )

    with center:
        start_year = st.slider(
            "Analysis Start",
            2000,
            2020,
            2012
        )

    with right:
        view_mode = st.selectbox(
            "Analysis Lens",
            [
                "Trend Structure",
                "Volatility Profile",
                "Momentum Signals"
            ]
        )

    stock_df = (
        df[df["Symbol"] == symbol]
        .copy()
    )

    stock_df = stock_df[
        stock_df["Date"].dt.year >= start_year
    ]

    stock_df = stock_df.sort_values(
        "Date"
    )

    if len(stock_df) == 0:

        st.warning("No data available")

    else:

        latest = stock_df.iloc[-1]
        first = stock_df.iloc[0]

        change = (
            (
                latest["Close"]
                -
                first["Close"]
            )
            /
            first["Close"]
        ) * 100

        c1,c2,c3,c4,c5 = st.columns(5)

        c1.metric(
            "Current Price",
            f"₹{latest['Close']:.0f}"
        )

        c2.metric(
            "Return %",
            f"{change:.1f}%"
        )

        c3.metric(
            "RSI",
            f"{latest['RSI']:.1f}"
        )

        c4.metric(
            "Momentum",
            f"{latest['Momentum_20']*100:.1f}%"
        )

        c5.metric(
            "Volume Ratio",
            f"{latest['Volume_Ratio']:.2f}x"
        )

        st.markdown("---")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["Close"],
                name="Price",
                line=dict(
                    color="#8B5CF6",
                    width=3
                )
            )
        )

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["MA_50"],
                name="MA50",
                line=dict(
                    color="#06B6D4"
                )
            )
        )

        fig.update_layout(
            height=500,
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.info(
            f"""
            {symbol} generated a cumulative
            return of {change:.1f}% during
            the selected analysis period.
            """
        )

        # ==========================================================
# EQUITY LAB
# ==========================================================

elif workspace == "Equity Lab":

    st.title("🧪 Equity Lab")
    st.caption(
        "Deep technical diagnostics and company intelligence"
    )

    st.markdown("---")

    col1, col2 = st.columns([1, 3])

    with col1:

        symbol = st.selectbox(
            "Select Equity",
            sorted(df["Symbol"].unique()),
            key="equity_lab_symbol"
        )

        analysis_mode = st.radio(
            "Workspace",
            [
                "Technical Structure",
                "Momentum Desk",
                "Company Snapshot"
            ]
        )

        start_year = st.slider(
            "History",
            2000,
            2020,
            2015,
            key="equity_lab_year"
        )

    stock_df = (
        df[df["Symbol"] == symbol]
        .copy()
    )

    stock_df = stock_df[
        stock_df["Date"].dt.year >= start_year
    ]

    stock_df = stock_df.sort_values("Date")

    if len(stock_df) == 0:
        st.warning("No records available.")
        st.stop()

    latest = stock_df.iloc[-1]

    # ======================================================
    # COMPANY SNAPSHOT
    # ======================================================

    if analysis_mode == "Company Snapshot":

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Latest Price",
            f"₹{latest['Close']:.0f}"
        )

        c2.metric(
            "RSI",
            f"{latest['RSI']:.1f}"
        )

        c3.metric(
            "Volatility",
            f"{latest['Volatility_20']*100:.1f}%"
        )

        c4.metric(
            "Volume Ratio",
            f"{latest['Volume_Ratio']:.2f}x"
        )

        st.markdown("---")

        if symbol in metadata["Symbol"].values:

            info = metadata[
                metadata["Symbol"] == symbol
            ].iloc[0]

            left, right = st.columns([1,1])

            with left:

                st.subheader("Corporate Profile")

                st.info(
                    f"""
                    Company:
                    {info.get('Company Name', symbol)}

                    Industry:
                    {info.get('Industry', 'N/A')}

                    Trading Symbol:
                    {symbol}
                    """
                )

            with right:

                st.subheader("Technical Status")

                trend = (
                    "Bullish"
                    if latest["Close"] > latest["MA_50"]
                    else "Bearish"
                )

                st.success(
                    f"""
                    Trend:
                    {trend}

                    RSI:
                    {latest['RSI']:.1f}

                    MACD:
                    {latest['MACD']:.2f}
                    """
                )

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["Close"],
                name="Close Price",
                line=dict(
                    width=3,
                    color="#8B5CF6"
                )
            )
        )

        fig.update_layout(
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ======================================================
    # TECHNICAL STRUCTURE
    # ======================================================

    elif analysis_mode == "Technical Structure":

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["Close"],
                name="Close",
                line=dict(
                    color="#8B5CF6",
                    width=3
                )
            )
        )

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["MA_20"],
                name="MA20"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["MA_50"],
                name="MA50"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=stock_df["Date"],
                y=stock_df["MA_200"],
                name="MA200"
            )
        )

        fig.update_layout(
            title=f"{symbol} Technical Structure",
            height=600,
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        left, right = st.columns(2)

        with left:

            bb = go.Figure()

            bb.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["BB_Upper"],
                    name="Upper Band"
                )
            )

            bb.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["BB_Lower"],
                    name="Lower Band"
                )
            )

            bb.update_layout(
                title="Volatility Envelope",
                height=350,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                bb,
                use_container_width=True
            )

        with right:

            rsi_fig = go.Figure()

            rsi_fig.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["RSI"],
                    line=dict(
                        color="#06B6D4"
                    )
                )
            )

            rsi_fig.add_hline(y=70)
            rsi_fig.add_hline(y=30)

            rsi_fig.update_layout(
                title="RSI Regime",
                height=350,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                rsi_fig,
                use_container_width=True
            )

    # ======================================================
    # MOMENTUM DESK
    # ======================================================

    elif analysis_mode == "Momentum Desk":

        left, right = st.columns(2)

        with left:

            macd = go.Figure()

            macd.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["MACD"],
                    name="MACD"
                )
            )

            macd.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["MACD_Signal"],
                    name="Signal"
                )
            )

            macd.update_layout(
                title="MACD Desk",
                height=400,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                macd,
                use_container_width=True
            )

        with right:

            momentum = go.Figure()

            momentum.add_trace(
                go.Scatter(
                    x=stock_df["Date"],
                    y=stock_df["Momentum_20"]*100,
                    name="Momentum"
                )
            )

            momentum.update_layout(
                title="20-Day Momentum",
                height=400,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                momentum,
                use_container_width=True
            )

# ==========================================================
# WEALTH STUDIO
# ==========================================================

elif workspace == "Wealth Studio":

    st.title("🏛 Wealth Studio")

    st.caption(
        "Portfolio engineering and growth simulation"
    )

    st.markdown("---")

    investor_type = st.select_slider(
        "Investor Profile",
        options=[
            "Conservative",
            "Balanced",
            "Aggressive"
        ]
    )

    profile_text = {
        "Conservative":
        "Capital preservation focused",

        "Balanced":
        "Moderate growth and stability",

        "Aggressive":
        "Maximum growth orientation"
    }

    st.info(
        profile_text[investor_type]
    )

    portfolio_indexed = (
        portfolio_df
        .set_index("Stock")
    )

    allocations = (
        portfolio_indexed[investor_type]
    )

    allocations = allocations[
        allocations > 1
    ]

    allocations = allocations.sort_values(
        ascending=False
    )

    # ======================================================
    # ALLOCATION ENGINE
    # ======================================================

    left, right = st.columns([1,1])

    with left:

        st.subheader(
            "Allocation Engine"
        )

        fig = px.treemap(
            names=allocations.index,
            parents=[""] * len(allocations),
            values=allocations.values,
            color=allocations.values,
            color_continuous_scale="Plasma"
        )

        fig.update_layout(
            height=500,
            paper_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.subheader(
            "Portfolio Components"
        )

        holdings = pd.DataFrame(
            {
                "Stock":
                allocations.index,

                "Weight (%)":
                allocations.values.round(2)
            }
        )

        st.dataframe(
            holdings,
            use_container_width=True,
            height=500
        )

    st.markdown("---")

    # ======================================================
    # PERFORMANCE LAB
    # ======================================================

    st.subheader(
        "Performance Laboratory"
    )

    available = [
        s
        for s in portfolio_indexed.index
        if s in returns.columns
    ]

    ret_port = returns[available]

    cards = st.columns(3)

    metrics_store = {}

    for profile in [
        "Conservative",
        "Balanced",
        "Aggressive"
    ]:

        w = portfolio_indexed.loc[
            available,
            profile
        ].values

        w = w / w.sum()

        pr = ret_port.dot(w)

        annual_return = (
            pr.mean() * 252 * 100
        )

        annual_vol = (
            pr.std()
            * np.sqrt(252)
            * 100
        )

        sharpe = (
            (annual_return/100)
            - 0.06
        ) / (annual_vol/100)

        metrics_store[profile] = {
            "return": annual_return,
            "vol": annual_vol,
            "sharpe": sharpe
        }

    for card, profile in zip(
        cards,
        ["Conservative","Balanced","Aggressive"]
    ):

        m = metrics_store[profile]

        with card:

            st.metric(
                profile,
                f"{m['return']:.1f}%"
            )

            st.caption(
                f"""
                Volatility:
                {m['vol']:.1f}%

                Sharpe:
                {m['sharpe']:.2f}
                """
            )

    # ======================================================
    # GROWTH SIMULATOR
    # ======================================================

    st.markdown("---")

    st.subheader(
        "Capital Growth Simulator"
    )

    capital = st.number_input(
        "Starting Capital",
        value=100000,
        min_value=10000,
        max_value=10000000,
        step=10000
    )

    colors = {
        "Conservative":"#10B981",
        "Balanced":"#06B6D4",
        "Aggressive":"#8B5CF6"
    }

    growth_fig = go.Figure()

    for profile in [
        "Conservative",
        "Balanced",
        "Aggressive"
    ]:

        w = portfolio_indexed.loc[
            available,
            profile
        ].values

        w = w / w.sum()

        portfolio_return = (
            ret_port.dot(w)
        )

        growth_curve = (
            (1 + portfolio_return)
            .cumprod()
            * capital
        )

        growth_fig.add_trace(
            go.Scatter(
                x=ret_port.index,
                y=growth_curve,
                name=profile,
                line=dict(
                    width=3,
                    color=colors[profile]
                )
            )
        )

    growth_fig.update_layout(
        height=550,
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white",
        title="Portfolio Growth Simulation"
    )

    st.plotly_chart(
        growth_fig,
        use_container_width=True
    )

    # ==========================================================
# RISK OBSERVATORY
# ==========================================================

elif workspace == "Risk Observatory":

    st.title("🛡 Risk Observatory")
    st.caption(
        "Advanced downside analysis and risk diagnostics"
    )

    st.markdown("---")

    tab1, tab2 = st.tabs(
        [
            "Asset Risk Monitor",
            "Risk Universe"
        ]
    )

    # ======================================================
    # ASSET RISK MONITOR
    # ======================================================

    with tab1:

        left, right = st.columns([1,2])

        with left:

            symbol = st.selectbox(
                "Asset",
                sorted(returns.columns),
                key="risk_symbol"
            )

            if symbol in risk_df.index:

                r = risk_df.loc[symbol]

                st.metric(
                    "Annual Return",
                    f"{r['Annual Return (%)']:.1f}%"
                )

                st.metric(
                    "Volatility",
                    f"{r['Annual Volatility (%)']:.1f}%"
                )

                st.metric(
                    "Sharpe",
                    f"{r['Sharpe Ratio']:.2f}"
                )

                st.metric(
                    "Sortino",
                    f"{r['Sortino Ratio']:.2f}"
                )

                st.metric(
                    "Beta",
                    f"{r['Beta']:.2f}"
                )

                st.metric(
                    "VaR 95%",
                    f"{r['VaR 95% (%)']:.2f}%"
                )

        with right:

            cumulative = (
                1 + returns[symbol]
            ).cumprod()

            drawdown = (
                (
                    cumulative
                    -
                    cumulative.cummax()
                )
                /
                cumulative.cummax()
            ) * 100

            fig = go.Figure()

            fig.add_trace(
                go.Scatter(
                    x=drawdown.index,
                    y=drawdown,
                    fill="tozeroy",
                    name="Drawdown",
                    line=dict(
                        color="#EF4444",
                        width=2
                    )
                )
            )

            fig.update_layout(
                title="Historical Drawdown Profile",
                height=400,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            hist = px.histogram(
                x=returns[symbol] * 100,
                nbins=80,
                title="Daily Return Distribution"
            )

            hist.update_layout(
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white",
                height=350
            )

            st.plotly_chart(
                hist,
                use_container_width=True
            )

    # ======================================================
    # RISK UNIVERSE
    # ======================================================

    with tab2:

        st.subheader(
            "Risk Ranking Engine"
        )

        display_cols = [
            "Annual Return (%)",
            "Annual Volatility (%)",
            "Sharpe Ratio",
            "Sortino Ratio",
            "Max Drawdown (%)",
            "Beta"
        ]

        ranked = (
            risk_df[display_cols]
            .sort_values(
                "Sharpe Ratio",
                ascending=False
            )
        )

        st.dataframe(
            ranked,
            use_container_width=True,
            height=500
        )

        st.markdown("---")

        scatter = risk_df.reset_index()

        scatter["Bubble"] = (
            scatter["Sharpe Ratio"]
            .clip(lower=0.1)
            * 12
        )

        fig = px.scatter(
            scatter,
            x="Annual Volatility (%)",
            y="Annual Return (%)",
            color="Sharpe Ratio",
            size="Bubble",
            hover_name="index",
            color_continuous_scale="Turbo"
        )

        fig.update_layout(
            height=550,
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ==========================================================
# AI FORECAST LAB
# ==========================================================

elif workspace == "AI Forecast Lab":

    st.title("🤖 AI Forecast Lab")
    st.caption(
        "Deep learning based price forecasting diagnostics"
    )

    st.markdown("---")

    try:

        pred_df = load_predictions()

        actual = pred_df["Actual"].values
        predicted = pred_df["Predicted"].values

        rmse = np.sqrt(
            np.mean(
                (actual - predicted) ** 2
            )
        )

        mae = np.mean(
            np.abs(actual - predicted)
        )

        r2 = 1 - (
            np.sum(
                (actual - predicted) ** 2
            )
            /
            np.sum(
                (actual - actual.mean()) ** 2
            )
        )

        direction_accuracy = (
            np.mean(
                (
                    np.diff(actual) > 0
                )
                ==
                (
                    np.diff(predicted) > 0
                )
            ) * 100
        )

        a,b,c,d = st.columns(4)

        a.metric(
            "RMSE",
            f"₹{rmse:.2f}"
        )

        b.metric(
            "MAE",
            f"₹{mae:.2f}"
        )

        c.metric(
            "R²",
            f"{r2:.4f}"
        )

        d.metric(
            "Direction Accuracy",
            f"{direction_accuracy:.1f}%"
        )

        st.markdown("---")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                y=actual,
                name="Observed"
            )
        )

        fig.add_trace(
            go.Scatter(
                y=predicted,
                name="Predicted"
            )
        )

        fig.update_layout(
            title="Observed vs Forecasted Price",
            height=550,
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        left,right = st.columns([1,1])

        with left:

            st.subheader(
                "Architecture Blueprint"
            )

            st.code("""
Input Layer
↓
LSTM (50)
↓
Dropout (0.2)
↓
LSTM (50)
↓
Dropout (0.2)
↓
Dense (25)
↓
Output (1)
            """)

        with right:

            comparison = pd.DataFrame({
                "Model":[
                    "Linear Regression",
                    "Random Forest",
                    "LSTM"
                ],
                "R2":[
                    0.62,
                    0.74,
                    r2
                ]
            })

            fig2 = px.bar(
                comparison,
                x="Model",
                y="R2",
                color="Model"
            )

            fig2.update_layout(
                height=350,
                paper_bgcolor="#111827",
                plot_bgcolor="#111827",
                font_color="white"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    except FileNotFoundError:

        st.error(
            "Prediction file missing."
        )

# ==========================================================
# INTELLIGENCE HUB
# ==========================================================

elif workspace == "Intelligence Hub":

    st.title("🧠 Intelligence Hub")
    st.caption(
        "Explainability, signals and anomaly detection"
    )

    st.markdown("---")

    symbol = st.selectbox(
        "Choose Asset",
        sorted(df["Symbol"].unique()),
        key="hub_symbol"
    )

    stock_df = (
        df[df["Symbol"] == symbol]
        .copy()
    )

    features = [
        "MA_20",
        "MA_50",
        "RSI",
        "MACD",
        "BB_Upper",
        "BB_Lower",
        "Volatility_20",
        "Volume_Ratio",
        "Momentum_5",
        "Momentum_20"
    ]

    stock_df = stock_df.dropna(
        subset=features + ["Close"]
    )

    # ======================================================
    # FEATURE ATTRIBUTION
    # ======================================================

    st.subheader(
        "Feature Attribution Engine"
    )

    correlations = (
        stock_df[features]
        .corrwith(
            stock_df["Close"]
        )
        .abs()
        .sort_values()
    )

    fig = px.bar(
        x=correlations.values,
        y=correlations.index,
        orientation="h",
        color=correlations.values,
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        height=500,
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ======================================================
    # SIGNAL ENGINE
    # ======================================================

    st.markdown("---")

    st.subheader(
        "Signal Engine"
    )

    latest = stock_df.iloc[-1]

    score = 0

    if latest["RSI"] < 30:
        score += 1

    elif latest["RSI"] > 70:
        score -= 1

    if latest["MACD"] > latest["MACD_Signal"]:
        score += 1
    else:
        score -= 1

    if latest["Close"] > latest["MA_20"]:
        score += 1
    else:
        score -= 1

    if score >= 2:

        st.success(
            f"""
            BUY SIGNAL

            Composite score:
            {score}

            Technical indicators
            show positive alignment.
            """
        )

    elif score <= -2:

        st.error(
            f"""
            SELL SIGNAL

            Composite score:
            {score}

            Momentum and trend
            indicators remain weak.
            """
        )

    else:

        st.warning(
            f"""
            HOLD SIGNAL

            Composite score:
            {score}

            Indicators currently
            provide mixed evidence.
            """
        )

    # ======================================================
    # ANOMALY DETECTOR
    # ======================================================

    st.markdown("---")

    st.subheader(
        "Anomaly Detector"
    )

    vol_data = (
        df[df["Symbol"] == symbol][
            [
                "Date",
                "Volatility_20"
            ]
        ]
        .dropna()
    )

    mean_vol = (
        vol_data["Volatility_20"]
        .mean()
    )

    std_vol = (
        vol_data["Volatility_20"]
        .std()
    )

    threshold = (
        mean_vol +
        (2 * std_vol)
    )

    anomalies = vol_data[
        vol_data["Volatility_20"] >
        threshold
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=vol_data["Date"],
            y=vol_data["Volatility_20"] * 100,
            name="Volatility"
        )
    )

    fig.add_hline(
        y=threshold * 100,
        line_dash="dash"
    )

    fig.add_trace(
        go.Scatter(
            x=anomalies["Date"],
            y=anomalies["Volatility_20"] * 100,
            mode="markers",
            name="Anomalies"
        )
    )

    fig.update_layout(
        height=500,
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        f"""
        {len(anomalies)} volatility anomalies
        detected for {symbol} using a
        2-standard-deviation threshold.
        """
    )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.caption(
    """
    MarketSphere AI • Portfolio Analytics •
    Risk Intelligence • Deep Learning Forecasts

    Educational Use Only.
    Not Investment Advice.
    """
)