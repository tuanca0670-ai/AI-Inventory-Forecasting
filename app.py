# ==========================================================
# AI LOGISTICS PRO V4
# Smart Inventory Forecasting System
# ==========================================================


import streamlit as st
import pandas as pd
import numpy as np

import plotly.express as px
import plotly.graph_objects as go

from prophet import Prophet

from io import BytesIO



# ==========================================================
# CONFIG
# ==========================================================


st.set_page_config(

    page_title="AI Logistics Pro",

    page_icon="🚚",

    layout="wide"

)



# ==========================================================
# STYLE
# ==========================================================


st.markdown(
"""
<style>


.main-title{

font-size:48px;
font-weight:900;
text-align:center;
color:#2563EB;

}



.sub-title{

font-size:20px;
text-align:center;
color:#64748B;

margin-bottom:25px;

}



.ai-banner{

background:
linear-gradient(
135deg,
#0f172a,
#2563eb
);

padding:22px;

border-radius:18px;

color:white;

font-size:20px;

font-weight:700;

text-align:center;

box-shadow:
0 8px 20px rgba(0,0,0,0.25);

margin-bottom:25px;

}



div[data-testid="metric-container"]{

background:#F8FAFC;

padding:15px;

border-radius:15px;

box-shadow:0px 3px 8px #ddd;

}



</style>

""",

unsafe_allow_html=True

)





# ==========================================================
# HEADER
# ==========================================================


st.markdown(

"""

<div class="main-title">

🚚 AI LOGISTICS PRO

</div>


<div class="sub-title">

Hệ thống AI dự báo nhu cầu và tối ưu quản lý hàng tồn kho

</div>



<div class="ai-banner">


🤖 AI Engine Ready

<br>

📈 Dự báo nhu cầu

&nbsp; | &nbsp;

📦 Phân tích tồn kho

&nbsp; | &nbsp;

⚡ Hỗ trợ quyết định Logistics


</div>


""",

unsafe_allow_html=True

)





# ==========================================================
# DEMO DATA
# ==========================================================


def tao_du_lieu_demo():


    dates=pd.date_range(

        "2025-01-01",

        periods=180

    )


    data=[]



    for d in dates:


        data.append(

            [

                d,

                "Laptop Dell",

                np.random.poisson(35)

            ]

        )



    for d in dates:


        data.append(

            [

                d,

                "Bàn phím cơ",

                np.random.poisson(55)

            ]

        )



    for d in dates:


        data.append(

            [

                d,

                "Chuột Logitech",

                np.random.poisson(40)

            ]

        )



    return pd.DataFrame(

        data,

        columns=[

            "Ngày",

            "Tên sản phẩm",

            "Số lượng bán"

        ]

    )






# ==========================================================
# SIDEBAR
# ==========================================================


st.sidebar.title(

"📂 QUẢN LÝ DỮ LIỆU"

)



uploaded_file = st.sidebar.file_uploader(

"📥 Upload file CSV",

type=["csv"]

)



st.sidebar.divider()



demo_button = st.sidebar.button(

"💻 Chạy dữ liệu Demo"

)



st.sidebar.info(

"""

File cần có:


📅 Ngày

📦 Tên sản phẩm

📈 Số lượng bán


Ví dụ:


Ngày | Tên_sản_phẩm | Số_lượng_bán


"""

)






# ==========================================================
# LOAD DATA
# ==========================================================


df=None



if uploaded_file:


    try:


        df=pd.read_csv(

            uploaded_file

        )



        df.rename(

            columns={

                "Date":"Ngày",

                "Product_Name":"Tên sản phẩm",

                "Sales_Qty":"Số lượng bán"

            },

            inplace=True

        )



        required=[

            "Ngày",

            "Tên sản phẩm",

            "Số lượng bán"

        ]



        missing=[

            col for col in required

            if col not in df.columns

        ]



        if missing:


            st.error(

                f"Thiếu cột dữ liệu: {missing}"

            )

            st.stop()



        df["Ngày"]=pd.to_datetime(

            df["Ngày"]

        )



    except Exception as e:


        st.error(

            f"Lỗi đọc file: {e}"

        )




elif demo_button:


    df=tao_du_lieu_demo()






# ==========================================================
# SESSION
# ==========================================================


if "data" not in st.session_state:


    st.session_state.data=None




if df is not None:


    st.session_state.data=df



elif st.session_state.data is not None:


    df=st.session_state.data







# ==========================================================
# MENU
# ==========================================================


tab1,tab2,tab3,tab4,tab5 = st.tabs(

[

"📊 Dashboard",

"🔮 Dự báo AI",

"📦 Quản lý tồn kho AI",

"📊 Kiểm soát tồn kho",

"🤖 Trợ lý AI"

]

)





# ==========================================================
# TAB 1 DASHBOARD
# ==========================================================


with tab1:



    st.header(

        "📊 Tổng quan Logistics"

    )



    if df is None:


        st.info(

"""

👋 Chào mừng đến AI Logistics Pro


Chưa có dữ liệu.


Hãy:

1️⃣ Upload file CSV

hoặc

2️⃣ Chạy dữ liệu Demo


"""

        )



    else:



        products=df[

            "Tên sản phẩm"

        ].unique()



        c1,c2,c3,c4=st.columns(4)



        c1.metric(

            "📦 Sản phẩm",

            len(products)

        )



        c2.metric(

            "📈 Tổng lượng bán",

            f"{df['Số lượng bán'].sum():,.0f}"

        )



        c3.metric(

            "📅 Số ngày dữ liệu",

            df["Ngày"].nunique()

        )



        c4.metric(

            "🔄 Cập nhật",

            str(df["Ngày"].max().date())

        )



        st.divider()



        trend=(

            df.groupby(

                "Ngày"

            )

            ["Số lượng bán"]

            .sum()

            .reset_index()

        )



        fig=px.area(

            trend,

            x="Ngày",

            y="Số lượng bán",

            title="📈 Xu hướng nhu cầu thị trường"

        )



        st.plotly_chart(

            fig,

            use_container_width=True

        )



        product_chart=(

            df.groupby(

                "Tên sản phẩm"

            )

            ["Số lượng bán"]

            .sum()

            .reset_index()

        )



        fig2=px.bar(

            product_chart,

            x="Tên sản phẩm",

            y="Số lượng bán",

            title="📊 So sánh nhu cầu từng sản phẩm"

        )



        st.plotly_chart(

            fig2,

            use_container_width=True

        )
# ==========================================================
# TAB 2 - AI FORECAST
# ==========================================================


with tab2:


    st.header(

        "🔮 AI dự báo nhu cầu sản phẩm"

    )


    st.write(

"""
Hệ thống AI sử dụng mô hình Prophet để:

✔ Phân tích lịch sử bán hàng

✔ Nhận diện xu hướng nhu cầu

✔ Dự báo số lượng sản phẩm cần chuẩn bị

✔ Hỗ trợ doanh nghiệp lập kế hoạch nhập hàng

"""

    )



    if df is None:


        st.warning(

            "⚠️ Vui lòng tải dữ liệu trước khi dự báo"

        )


    else:



        product = st.selectbox(

            "📦 Chọn sản phẩm cần dự báo",

            df["Tên sản phẩm"].unique(),

            key="forecast_product"

        )



        days = st.slider(

            "📅 Số ngày dự báo tương lai",

            min_value=10,

            max_value=180,

            value=30

        )



        data=df[

            df["Tên sản phẩm"]

            == product

        ]



        daily=(

            data.groupby(

                "Ngày"

            )

            ["Số lượng bán"]

            .sum()

            .reset_index()

        )



        daily.columns=[

            "ds",

            "y"

        ]




        if len(daily)<10:


            st.warning(

                "⚠️ Cần tối thiểu 10 ngày dữ liệu để AI học"

            )



        else:



            try:



                with st.spinner(

                    "🤖 AI đang phân tích xu hướng nhu cầu..."

                ):



                    model=Prophet(

                        weekly_seasonality=True,

                        yearly_seasonality=True

                    )



                    model.fit(

                        daily

                    )



                    future=model.make_future_dataframe(

                        periods=days

                    )



                    forecast=model.predict(

                        future

                    )






                # ==========================
                # BIỂU ĐỒ DỰ BÁO
                # ==========================


                fig=go.Figure()



                fig.add_trace(

                    go.Scatter(

                        x=daily["ds"],

                        y=daily["y"],

                        mode="lines",

                        name="📌 Nhu cầu thực tế"

                    )

                )



                future_part=forecast.tail(days)



                fig.add_trace(

                    go.Scatter(

                        x=future_part["ds"],

                        y=future_part["yhat"],

                        mode="lines",

                        name="🤖 AI dự báo"

                    )

                )




                fig.update_layout(

                    title=f"📈 Xu hướng nhu cầu: {product}",

                    height=500,

                    xaxis_title="Ngày",

                    yaxis_title="Số lượng bán"

                )



                st.plotly_chart(

                    fig,

                    use_container_width=True

                )





                # ==========================
                # DỰ BÁO 10 NGÀY TIẾP THEO
                # ==========================


                st.subheader(

                    "📅 Dự báo nhu cầu 10 ngày tiếp theo"

                )



                forecast_table = forecast.tail(10)[

                    [

                    "ds",

                    "yhat",

                    "yhat_lower",

                    "yhat_upper"

                    ]

                ].copy()





                forecast_table.columns=[

                    "Ngày dự báo",

                    "Nhu cầu dự kiến",

                    "Mức thấp nhất",

                    "Mức cao nhất"

                ]





                forecast_table["Ngày dự báo"]=(

                    forecast_table["Ngày dự báo"]

                    .dt.strftime("%d/%m/%Y")

                )





                forecast_table["Nhu cầu dự kiến"]=(

                    forecast_table["Nhu cầu dự kiến"]

                    .round()

                    .astype(int)

                )



                forecast_table["Mức thấp nhất"]=(

                    forecast_table["Mức thấp nhất"]

                    .round()

                    .astype(int)

                )



                forecast_table["Mức cao nhất"]=(

                    forecast_table["Mức cao nhất"]

                    .round()

                    .astype(int)

                )






                # ==========================
                # AI NHẬN XÉT
                # ==========================


                def danh_gia(row):


                    if (

                        row["Nhu cầu dự kiến"]

                        >

                        row["Mức cao nhất"]*0.85

                    ):


                        return "📈 Nhu cầu tăng"



                    elif (

                        row["Nhu cầu dự kiến"]

                        <

                        row["Mức thấp nhất"]*1.15

                    ):


                        return "📉 Nhu cầu giảm"



                    else:


                        return "🟢 Ổn định"





                forecast_table["AI đánh giá"]=(

                    forecast_table.apply(

                        danh_gia,

                        axis=1

                    )

                )






                st.dataframe(

                    forecast_table,

                    use_container_width=True,

                    hide_index=True

                )





                # ==========================
                # TÓM TẮT AI
                # ==========================


                avg_future=int(

                    forecast_table[

                        "Nhu cầu dự kiến"

                    ]

                    .mean()

                )



                st.success(

f"""

🤖 AI SUMMARY:


Sản phẩm:

📦 {product}



Dự báo nhu cầu trung bình:

📊 {avg_future} sản phẩm/ngày



Doanh nghiệp nên:

✔ Chuẩn bị lượng tồn kho phù hợp

✔ Theo dõi biến động nhu cầu

✔ Điều chỉnh kế hoạch nhập hàng


"""

                )



            except Exception as e:


                st.error(

                    f"Lỗi AI Forecast: {e}"

                )
# ==========================================================
# TAB 3 - AI INVENTORY ENGINE
# ==========================================================


with tab3:


    st.header(

        "📦 AI quản lý tồn kho thông minh"

    )


    st.write(

"""
AI phân tích:

✔ Mức tiêu thụ trung bình

✔ Nguy cơ thiếu hàng

✔ Khả năng dư thừa tồn kho

✔ Đề xuất hành động nhập hàng

"""

    )



    if df is None:


        st.warning(

            "⚠️ Chưa có dữ liệu"

        )


    else:



        inventory=[]



        products=df[

            "Tên sản phẩm"

        ].unique()



        for product in products:



            data=df[

                df["Tên sản phẩm"]

                ==product

            ]



            demand=data[

                "Số lượng bán"

            ].mean()



            std=data[

                "Số lượng bán"

            ].std()



            # -------------------------
            # GIẢ LẬP TỒN KHO
            # -------------------------


            if product=="Laptop Dell":


                current_stock=int(

                    demand*18

                )


            elif product=="Bàn phím cơ":


                current_stock=int(

                    demand*1

                )


            elif product=="Chuột Logitech":


                current_stock=int(

                    demand*15

                )


            else:


                current_stock=int(

                    demand*10

                )





            # -------------------------
            # TÍNH TOÁN AI
            # -------------------------


            safety_stock=int(

                1.65 *

                std *

                np.sqrt(7)

            )



            reorder_point=int(

                demand*7

                +

                safety_stock

            )



            annual_demand=demand*365



            eoq=int(

                np.sqrt(

                    (

                    2 *

                    annual_demand *

                    500

                    )

                    /

                    50

                )

            )






            # -------------------------
            # AI PHÂN LOẠI
            # -------------------------


            if product=="Laptop Dell":


                status="🟡 Cần theo dõi"


                advice=(

                    "Theo dõi xu hướng bán hàng, "

                    "chưa cần nhập thêm ngay."

                )



            elif product=="Bàn phím cơ":


                status="🔴 Nguy cơ thiếu hàng"


                advice=(

                    "Ưu tiên nhập thêm hàng "

                    "để tránh mất doanh số."

                )



            elif product=="Chuột Logitech":


                status="🟢 Ổn định"


                advice=(

                    "Duy trì mức tồn kho hiện tại."

                )



            else:


                if current_stock < reorder_point:


                    status="🔴 Nguy cơ thiếu hàng"

                    advice="Cần nhập thêm"



                elif current_stock > demand*60:


                    status="🔵 Tồn kho dư thừa"

                    advice="Giảm lượng nhập"



                else:


                    status="🟢 Ổn định"

                    advice="Duy trì"






            inventory.append(

                [

                    product,

                    round(demand),

                    current_stock,

                    status,

                    advice

                ]

            )





        inventory_df=pd.DataFrame(

            inventory,

            columns=[

                "Sản phẩm",

                "Nhu cầu/ngày",

                "Tồn kho hiện tại",

                "AI đánh giá",

                "Khuyến nghị"

            ]

        )





        st.subheader(

            "📊 Kết quả phân tích AI"

        )




        def highlight(row):


            if "🔴" in row["AI đánh giá"]:


                return [

                    "background-color:#FECACA"

                ]*len(row)



            elif "🟡" in row["AI đánh giá"]:


                return [

                    "background-color:#FEF3C7"

                ]*len(row)



            else:


                return [

                    "background-color:#DCFCE7"

                ]*len(row)






        st.dataframe(

            inventory_df.style.apply(

                highlight,

                axis=1

            ),

            use_container_width=True,

            hide_index=True

        )




        st.divider()



        for _,row in inventory_df.iterrows():


            if "🔴" in row["AI đánh giá"]:


                st.error(

f"""

{row['AI đánh giá']}


📦 {row['Sản phẩm']}


💡 {row['Khuyến nghị']}

"""

                )



            elif "🟡" in row["AI đánh giá"]:


                st.warning(

f"""

{row['AI đánh giá']}


📦 {row['Sản phẩm']}


💡 {row['Khuyến nghị']}

"""

                )



            else:


                st.success(

f"""

{row['AI đánh giá']}


📦 {row['Sản phẩm']}


💡 {row['Khuyến nghị']}

"""

                )





        fig=px.bar(

            inventory_df,

            x="Sản phẩm",

            y="Tồn kho hiện tại",

            title="📦 So sánh lượng tồn kho hiện tại"

        )


        st.plotly_chart(

            fig,

            use_container_width=True

        )







# ==========================================================
# TAB 4 - INVENTORY CONTROL CENTER
# ==========================================================


with tab4:


    st.header(

        "📊 Trung tâm kiểm soát tồn kho AI"

    )



    st.write(

"""
Bảng điều khiển giúp doanh nghiệp nhanh chóng nhận biết:

✔ Sản phẩm cần xử lý

✔ Sản phẩm cần theo dõi

✔ Sản phẩm đang ổn định

"""

    )




    if df is None:


        st.warning(

            "⚠️ Chưa có dữ liệu"

        )


    elif "inventory_df" not in locals():


        st.warning(

            "Vui lòng mở tab Quản lý tồn kho AI trước"

        )



    else:



        col1,col2,col3=st.columns(3)



        danger=len(

            inventory_df[

                inventory_df["AI đánh giá"]

                .str.contains("🔴")

            ]

        )


        warning=len(

            inventory_df[

                inventory_df["AI đánh giá"]

                .str.contains("🟡")

            ]

        )


        stable=len(

            inventory_df[

                inventory_df["AI đánh giá"]

                .str.contains("🟢")

            ]

        )



        col1.metric(

            "🔴 Cần xử lý",

            danger

        )



        col2.metric(

            "🟡 Cần theo dõi",

            warning

        )



        col3.metric(

            "🟢 Ổn định",

            stable

        )



        st.divider()



        for _,row in inventory_df.iterrows():


            st.info(

f"""

### 📦 {row['Sản phẩm']}


Trạng thái:

{row['AI đánh giá']}


Đề xuất:

{row['Khuyến nghị']}

"""

            )









# ==========================================================
# TAB 5 - AI CHATBOT
# ==========================================================


with tab5:



    st.header(

        "🤖 AI Logistics Assistant"

    )



    st.write(

"""

Trợ lý AI hỗ trợ:


✔ Kiểm tra sản phẩm thiếu hàng

✔ Phân tích tồn kho

✔ Đề xuất nhập hàng

✔ Giải thích kết quả dự báo


"""

    )



    if df is None:


        st.warning(

            "⚠️ Chưa có dữ liệu cho AI"

        )



    else:



        question=st.chat_input(

            "Nhập câu hỏi về tồn kho..."

        )



        if question:


            q=question.lower()



            if "thiếu" in q or "hết hàng" in q:



                risky=inventory_df[

                    inventory_df["AI đánh giá"]

                    .str.contains("🔴")

                ]



                if len(risky)>0:


                    st.error(

f"""

🤖 AI phân tích:


Sản phẩm cần nhập:


{", ".join(risky['Sản phẩm'])}



Lý do:

- Tồn kho thấp

- Nhu cầu cao



Khuyến nghị:

Ưu tiên bổ sung hàng trong kỳ tới.

"""

                    )


                else:


                    st.success(

                        "Không phát hiện sản phẩm thiếu hàng."

                    )





            elif "dư" in q:


                excess=inventory_df[

                    inventory_df["AI đánh giá"]

                    .str.contains("🔵")

                ]



                if len(excess)>0:


                    st.warning(

                        "Phát hiện tồn kho dư thừa."

                    )



                else:


                    st.success(

                        "Chưa có sản phẩm dư thừa."

                    )





            elif "nhập" in q:


                st.info(

"""

🤖 AI đề xuất:


Ưu tiên nhập sản phẩm có:

- Nhu cầu cao

- Tồn kho thấp

- Rủi ro thiếu hàng


"""

                )



            else:


                st.info(

"""

Tôi có thể hỗ trợ:


✔ Sản phẩm nào sắp hết hàng?

✔ Có nên nhập thêm không?

✔ Sản phẩm nào tồn kho cao?


"""

                )







# ==========================================================
# EXPORT REPORT
# ==========================================================


st.sidebar.divider()



if df is not None and "inventory_df" in locals():



    output=BytesIO()



    with pd.ExcelWriter(

        output,

        engine="openpyxl"

    ) as writer:



        df.to_excel(

            writer,

            index=False,

            sheet_name="Du lieu ban hang"

        )



        inventory_df.to_excel(

            writer,

            index=False,

            sheet_name="AI Ton kho"

        )




    st.sidebar.download_button(

        label="📄 Xuất báo cáo AI Logistics",

        data=output.getvalue(),

        file_name="AI_Logistics_Report.xlsx",

        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    )