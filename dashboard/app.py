import plotly.express as px
import streamlit as st
import joblib
import pandas as pd
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="SupplyShield AI",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
    <style>

    section[data-testid="stSidebar"]{
        background-color:#111827;
    }

    div.stButton > button{
        width:100%;
        text-align:left;
        background:transparent;
        border:none;
        padding:12px;
        border-radius:10px;
        color:white;
        font-size:16px;
    }

    div.stButton > button:hover{
        background:#1f2937;
    }

    </style>
    """, unsafe_allow_html=True)
st.markdown("""
    <style>

    /* Main Background */
    .main {
        background-color: #0e1117;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #161b22;
    }

    /* Headers */
    h1, h2, h3 {
        color: #00BFFF;
    }

    /* KPI Cards */
    .metric-card {
        background-color: #1e1e1e;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        border: 1px solid #333;
        margin-bottom: 10px;
    }

    .metric-title {
        font-size: 16px;
        color: #888;
    }

    .metric-value {
        font-size: 32px;
        font-weight: bold;
        color: #00BFFF;
    }

    </style>
    """, unsafe_allow_html=True)

df = pd.read_csv("data/raw/supply_chain_data.csv")

supplier_model = joblib.load(
    "models/supplier_risk_model.pkl"
)

inventory_model = joblib.load(
    "models/inventory_risk_model.pkl"
)

delay_model = joblib.load(
    "models/shipment_delay_model.pkl"
)

st.set_page_config(
    page_title="SupplyShield AI",
    layout="wide"
)

st.markdown("""
    <h1 style='text-align:center; color:#00BFFF;'>
    🚚 SupplyShield AI - BY LOVNEESH AGRAWAL
    </h1>

    <h4 style='text-align:center; color:gray;'>
    Autonomous Supply Chain Risk Intelligence Platform
    </h4>
    """, unsafe_allow_html=True)


with st.sidebar:

    st.title("🚚 SupplyShield AI")

    st.markdown("---")

    st.subheader("Dashboard")

    if st.button("🏠 Home"):
        st.session_state.page = "Home"

    st.markdown("---")

    st.subheader("Prediction")

    if st.button("🛡 Supplier Risk"):
        st.session_state.page = "Supplier Risk"

    if st.button("📦 Inventory Risk"):
        st.session_state.page = "Inventory Risk"

    if st.button("🚚 Delay Risk"):
        st.session_state.page = "Delay Risk"

    st.markdown("---")

    st.subheader("Analytics")

    if st.button("📊 Supplier Analytics"):
        st.session_state.page = "Supplier Analytics"

    if st.button("📈 Inventory Analytics"):
        st.session_state.page = "Inventory Analytics"

    if st.button("🌍 Shipment Analytics"):
        st.session_state.page = "Shipment Analytics"

    st.markdown("---")

    st.subheader("Insights")

    if st.button("💡 Business Insights"):
        st.session_state.page = "Business Insights"

if "page" not in st.session_state:
    st.session_state.page = "Home"

page = st.session_state.page

if page == "Home":

    st.info("""
    Welcome to SupplyShield AI.

    This platform helps organizations:

    • Predict Supplier Risks

    • Detect Inventory Shortages

    • Analyze Shipment Delays

    • Generate Supply Chain Insights
    """)

    st.header("📊 Project Overview")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Supplier Model</div>
            <div class="metric-value">70%</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Inventory Model</div>
            <div class="metric-value">65%</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Delay Model</div>
            <div class="metric-value">40%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Products", len(df))

    with col2:
        st.metric(
            "Suppliers",
            df["Supplier name"].nunique()
        )

    with col3:
        st.metric(
            "Avg Lead Time",
            round(df["Lead times"].mean(),2)
        )

    with col4:
        st.metric(
            "Avg Shipping Cost",
            round(df["Shipping costs"].mean(),2)
        )
    
    st.markdown("---")
    risk_counts = {
        "Low":26,
        "Medium":59,
        "High":15
    }

    fig = px.pie(
        names=list(risk_counts.keys()),
        values=list(risk_counts.values()),
        title="Supplier Risk Distribution"
    )
    fig.update_layout(
        template="plotly_dark"
    )
    st.plotly_chart(fig,use_container_width=True)
    inventory_counts = {
    "Low":69,
    "Medium":18,
    "High":13
    }

    fig = px.bar(
        x=list(inventory_counts.keys()),
        y=list(inventory_counts.values()),
        title="Inventory Risk Distribution"
    )
    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)
    delay_counts = {
    "Low":35,
    "Medium":32,
    "High":33
    }

    fig = px.bar(
        x=list(delay_counts.keys()),
        y=list(delay_counts.values()),
        title="Shipment Delay Distribution"
    )
    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)
    

    st.markdown("---")
    st.subheader("🏗️ SupplyShield AI Architecture")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("""
        📊 DATA LAYER

        • Supply Chain Dataset

        • Data Cleaning

        • Feature Engineering
        """)

    with col2:
        st.warning("""
        🤖 ML LAYER

        • Supplier Risk Model

        • Inventory Risk Model

        • Delay Risk Model
        """)

    with col3:
        st.success("""
        📈 BUSINESS LAYER

        • Dashboard

        • Analytics

        • Business Insights
        """)
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)

elif page=="Dataset Explorer":

    st.header("Dataset Explorer")

    st.dataframe(df)

    st.write(df.describe())
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)

elif page == "Supplier Risk":

    st.markdown("""
    # 🏭 Supplier Risk Prediction

    Analyze supplier reliability using AI-powered risk scoring.
    """)
    with st.container(border=True):

    # all inputs here
        col1, col2 = st.columns(2)

        with col1:
            lead_time = st.number_input(
                "Lead Time",
                min_value=1,
                max_value=30,
                value=15
            )

            defect_rate = st.number_input(
                "Defect Rate",
                min_value=0.0,
                max_value=5.0,
                value=2.0
            )

            shipping_cost = st.number_input(
                "Shipping Cost",
                min_value=0.0,
                value=5.0
            )

        with col2:
            manufacturing_cost = st.number_input(
                "Manufacturing Cost",
                min_value=0.0,
                value=5000.0
            )

            production_volume = st.number_input(
                "Production Volume",
                min_value=0,
                value=500
            )

            order_qty = st.number_input(
                "Order Quantity",
                min_value=0,
                value=50
            )
            stock_level = st.slider(
            "Stock Level",
            0,
            100,
            40
            )
    predict = st.button(
        "Analyze Supplier Risk",
        use_container_width=True
    )
    if predict:

        input_data = [[
            
            lead_time,
            defect_rate,
            shipping_cost,
            manufacturing_cost,
            production_volume,
            order_qty,
            stock_level
        ]]

        prediction = supplier_model.predict(
            input_data
        )[0]

        risk_map = {
            0: "High Risk",
            1: "Low Risk",
            2: "Medium Risk"
        }

        risk_text = risk_map[prediction]

        if risk_text == "High Risk":

            st.error(
                f"🔴 HIGH RISK\n\nImmediate attention required."
            )

        elif risk_text == "Medium Risk":

            st.warning(
                f"🟡 MEDIUM RISK\n\nMonitor supplier closely."
            )

        else:

            st.success(
                f"🟢 LOW RISK\n\nSupplier operating normally."
            )
        st.markdown("---")
        st.markdown("""
        <div style='text-align:center;color:gray'>

        🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

        Built with Python, Scikit-Learn, Streamlit & Plotly

        © 2026

        </div>
        """, unsafe_allow_html=True)
elif page == "Inventory Risk":

    st.header("📦 Inventory Risk Prediction")

    lead_time = st.number_input(
        "Lead Time",
        min_value=1,
        max_value=30,
        value=15,
        key="inv_lead"
    )

    order_qty = st.number_input(
        "Order Quantity",
        min_value=1,
        value=50,
        key="inv_order"
    )

    availability = st.number_input(
        "Availability",
        min_value=0,
        max_value=100,
        value=50,
        key="inv_avail"
    )
    if st.button("Predict Inventory Risk"):

        input_data = [[
            lead_time,
            order_qty,
            availability
        ]]

        import pandas as pd

        input_df = pd.DataFrame({
            "Lead times":[lead_time],
            "Order quantities":[order_qty],
            "Availability":[availability]
        })

        prediction = inventory_model.predict(
            input_df
        )[0]

        risk_map = {
            0: "High Risk",
            1: "Low Risk",
            2: "Medium Risk"
        }
        st.write("Raw Prediction:", prediction)

        risk_text = risk_map[prediction]

        if risk_text == "High Risk":
            st.error(f"🔴 Prediction: {risk_text}")

        elif risk_text == "Medium Risk":
            st.warning(f"🟡 Prediction: {risk_text}")

        else:
            st.success(f"🟢 Prediction: {risk_text}")
        st.markdown("---")
        st.markdown("""
        <div style='text-align:center;color:gray'>

        🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

        Built with Python, Scikit-Learn, Streamlit & Plotly

        © 2026

        </div>
        """, unsafe_allow_html=True)
elif page == "Delay Risk":

    st.header("🚚 Shipment Delay Risk")

    st.write(
        """
        Model predicts shipment delay risk.

        Features:

        - Lead Times
        - Shipping Costs
        - Transportation Modes
        - Routes
        """
    )
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)

elif page == "Supplier Analytics":

    st.header("🏭 Supplier Analytics")

    st.subheader("Supplier Distribution")

    supplier_counts = (
        df["Supplier name"]
        .value_counts()
        .reset_index()
    )

    supplier_counts.columns = [
        "Supplier",
        "Count"
    ]

    fig = px.bar(
        supplier_counts,
        x="Supplier",
        y="Count",
        title="Products per Supplier"
    )
    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.subheader("Inspection Results")

    fig2 = px.pie(
        df,
        names="Inspection results",
        title="Inspection Status"
    )
    fig2.update_layout(
        template="plotly_dark"
    )
    st.plotly_chart(
        fig2,
        use_container_width=True
    )
    st.subheader("Defect Rate Distribution")

    fig3 = px.histogram(
        df,
        x="Defect rates",
        nbins=20,
        title="Defect Rate Distribution"
    )
    fig3.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)
elif page == "Inventory Analytics":

    st.header("📦 Inventory Analytics")
    st.subheader("Stock Level Distribution")
    col1,col2,col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Stock",
            round(df["Stock levels"].mean(),2)
        )

    with col2:
        st.metric(
            "Average Demand",
            round(df["Number of products sold"].mean(),2)
        )

    with col3:
        st.metric(
            "Total Revenue",
            round(df["Revenue generated"].sum(),2)
        )

    fig = px.histogram(
        df,
        x="Stock levels",
        nbins=20,
        title="Stock Levels"
    )
    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Demand Distribution")

    fig2 = px.histogram(
        df,
        x="Number of products sold",
        nbins=20,
        title="Products Sold"
    )
    fig2.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )
    st.subheader("Stock vs Demand")

    fig3 = px.scatter(
        df,
        x="Stock levels",
        y="Number of products sold",
        color="Product type",
        title="Stock vs Products Sold"
    )
    fig3.update_layout(
        template="plotly_dark"
    )
    st.plotly_chart(
        fig3,
        use_container_width=True
    )
    st.subheader("Revenue by Product Type")

    revenue_df = (
        df.groupby("Product type")
        ["Revenue generated"]
        .sum()
        .reset_index()
        )

    fig4 = px.bar(
        revenue_df,
        x="Product type",
        y="Revenue generated",
        title="Revenue by Product Type"
    )
    fig4.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)
    


elif page == "Shipment Analytics":

    st.header("🚚 Shipment Analytics")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Avg Shipping Time",
            round(df["Shipping times"].mean(),2)
        )

    with col2:
        st.metric(
            "Avg Shipping Cost",
            round(df["Shipping costs"].mean(),2)
        )

    with col3:
        st.metric(
            "Avg Lead Time",
            round(df["Lead times"].mean(),2)
        )
    st.subheader("Transportation Modes")

    fig1 = px.pie(
        df,
        names="Transportation modes",
        title="Transportation Mode Distribution"
    )
    fig1.update_layout(
        template="plotly_dark"
    )   

    st.plotly_chart(
        fig1,
        use_container_width=True
    )
    st.subheader("Route Distribution")

    route_df = (
        df["Routes"]
        .value_counts()
        .reset_index()
    )

    route_df.columns = [
        "Route",
        "Count"
    ]

    fig2 = px.bar(
        route_df,
        x="Route",
        y="Count",
        title="Routes Used"
    )
    fig2.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )
    st.subheader("Shipping Cost Distribution")

    fig3 = px.histogram(
        df,
        x="Shipping costs",
        nbins=20,
        title="Shipping Costs"
    )
    fig3.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )
    st.subheader("Shipping Cost vs Shipping Time")

    fig5 = px.scatter(
        df,
        x="Shipping costs",
        y="Shipping times",
        color="Transportation modes",
        title="Cost vs Shipping Time"
    )
    fig5.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )
    st.subheader("Lead Time vs Shipping Time")

    fig6 = px.scatter(
        df,
        x="Lead times",
        y="Shipping times",
        color="Routes",
        title="Lead Time vs Shipping Time"
    )
    fig6.update_layout(
        template="plotly_dark"
    )
    st.plotly_chart(
        fig6,
        use_container_width=True
    )
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)


    
elif page == "Business Insights":

    st.header("💡 Business Insights & Recommendations")
    col1,col2,col3 = st.columns(3)

    with col1:
        st.metric(
            "Supplier Model Accuracy",
            "70%"
        )

    with col2:
        st.metric(
            "Inventory Model Accuracy",
            "65%"
        )

    with col3:
        st.metric(
            "Delay Model Accuracy",
            "40%"
        )
    st.subheader("🔍 Key Findings")

    st.info("""
    1. Defect Rate is the strongest predictor of Supplier Risk.

    2. Low stock levels combined with high demand increase Inventory Risk.

    3. Shipping Time is the primary contributor to Delay Risk.

    4. Medium Risk suppliers form the largest group in the dataset.

    5. Most shipments are transported through Road and Rail.
    """)
    st.subheader("📈 Recommendations")

    st.success("""
    ✔ Increase supplier quality audits.

    ✔ Maintain higher safety stock for fast-selling products.

    ✔ Monitor suppliers with high defect rates.

    ✔ Optimize shipping routes with high lead times.

    ✔ Diversify suppliers to reduce dependency risk.
    """)
    st.subheader("⚠️ Highest Risk Supplier")

    risk_supplier = (
        df.groupby("Supplier name")["Defect rates"]
        .mean()
        .sort_values(ascending=False)
        .head(1)
    )

    st.write(risk_supplier)
    st.subheader("💰 Highest Revenue Product Category")

    top_product = (
        df.groupby("Product type")["Revenue generated"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    st.write(top_product)
    st.subheader("🏆 Supply Chain Health Score")

    health_score = 78

    st.progress(health_score/100)

    st.write(f"Overall Health Score: {health_score}/100")
    st.subheader("🚀 Project Impact")

    st.write("""
    SupplyShield AI helps organizations:

    • Predict Supplier Risks

    • Detect Inventory Shortages

    • Identify Shipment Delay Risks

    • Improve Supply Chain Visibility

    • Support Data-Driven Decision Making
    """)
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center;color:gray'>

    🚚 SupplyShield AI-BY LOVNEESH AGRAWAL

    Built with Python, Scikit-Learn, Streamlit & Plotly

    © 2026

    </div>
    """, unsafe_allow_html=True)
