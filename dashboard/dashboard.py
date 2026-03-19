import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

sns.set(style='dark')

# Load data dari file csv
df = pd.read_csv("main_data.csv")

st.title("Bike Sharing Dashboard ")

total_rentals = df["cnt"].sum()
st.metric("Total Penyewaan Sepeda", total_rentals)

# Pertanyaan no. 1
st.subheader("Perbandingan Penyewaan: Member vs Non-Member")

member_data = df[["casual", "registered"]].sum()

fig1, ax1 = plt.subplots()
ax1.pie(
    member_data,
    labels=["Non-Member", "Member"],
    autopct='%1.1f%%',
    colors=["#FFC0CB", "#ADD8E6"]
)
ax1.set_title("Proporsi Penyewaan Sepeda")
st.pyplot(fig1)

st.write("""Terlihat bahwa penyewaan sepeda didominasi oleh pengguna **member** dibandingkan non-member.""")

# Petanyaan no. 2
st.subheader("Rata-rata Penyewaan Berdasarkan Cuaca")

weather_avg = df.groupby("weathersit")["cnt"].mean()

fig2, ax2 = plt.subplots()
ax2.pie(
    weather_avg,
    labels=weather_avg.index,
    autopct='%1.1f%%',
    colors=["#A8DADC", "#FFD166", "#EF476F"]
)
ax2.set_title("Distribusi Penyewaan Berdasarkan Cuaca")
st.pyplot(fig2)

st.write("""Penyewaan sepeda cenderung lebih tinggi pada kondisi cuaca yang baik.""")

# Analisis Lanjutan
st.subheader("Distribusi Penyewaan Berdasarkan Suhu")

fig3, ax3 = plt.subplots()
sns.histplot(
    df,
    x="cnt",
    hue="temp_cat",
    multiple="stack"
)
ax3.set_title("Distribusi Penyewaan Berdasarkan Kategori Suhu")
st.pyplot(fig3)

st.write("""Distribusi menunjukkan bahwa suhu yang lebih hangat cenderung memiliki jumlah penyewaan lebih tinggi.""")