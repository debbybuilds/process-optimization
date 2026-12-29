import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", context="notebook")

# 1. Load data
agency = pd.read_csv("data/processed/agency_sla_summary.csv")
complaints = pd.read_csv("data/processed/complaint_bottlenecks.csv")
monthly = pd.read_csv("data/processed/monthly_borough_trend.csv")

# 2. Enrich agency summary with backlog and data quality rates
agency["open_pct"] = (100.0 * agency["open_tickets"] / agency["total_tickets"]).round(2)
agency["negative_duration_pct"] = (100.0 * agency["invalid_negative_tickets"] / agency["total_tickets"]).round(2)
agency.to_csv("data/processed/agency_sla_summary_enriched.csv", index=False)

# 3. Print validation summary
print("=== AGENCY SLA & BACKLOG SUMMARY ===")
print(agency[["agency", "total_tickets", "open_tickets", "open_pct",
              "invalid_negative_tickets", "median_resolution_hours",
              "p90_resolution_hours", "pct_closed_within_72h"]].to_string(index=False))

print("\n=== TOP COMPLAINT BOTTLENECKS (SORTED BY 72H BREACH %) ===")
print(complaints.sort_values("pct_breached_72h", ascending=False)[
    ["complaint_type", "agency", "total_tickets", "median_resolution_hours", "pct_breached_72h"]
].to_string(index=False))

# 4. Chart 1: Agency 72h SLA Compliance vs Open Backlog %
fig, axes = plt.subplots(1, 2, figsize=(13, 6), sharey=True)
agency_sorted = agency.sort_values("pct_closed_within_72h", ascending=True)

sns.barplot(data=agency_sorted, y="agency", x="pct_closed_within_72h", color="#2E86AB", ax=axes[0])
axes[0].set_title("72-Hour SLA Compliance (%) by Agency", fontsize=12, fontweight="bold")
axes[0].set_xlabel("% Valid Closed Tickets <= 72 Hours")
axes[0].set_ylabel("Agency")
axes[0].set_xlim(0, 105)

sns.barplot(data=agency_sorted, y="agency", x="open_pct", color="#E07A5F", ax=axes[1])
axes[1].set_title("Open Ticket Backlog (%) by Agency", fontsize=12, fontweight="bold")
axes[1].set_xlabel("% of Total Tickets Still Open")
axes[1].set_ylabel("")
axes[1].set_xlim(0, max(50, agency_sorted["open_pct"].max() + 5))

plt.tight_layout()
plt.savefig("images/agency_sla_backlog.png", dpi=300)
plt.close()

# 5. Chart 2: Complaint Type Bottlenecks (72h Breach Rate)
fig, ax = plt.subplots(figsize=(10, 6))
comp_sorted = complaints.sort_values("pct_breached_72h", ascending=True)
comp_sorted["label"] = comp_sorted["complaint_type"] + " (" + comp_sorted["agency"] + ")"

sns.barplot(data=comp_sorted, y="label", x="pct_breached_72h", color="#D1495B", ax=ax)
ax.set_title("Top Complaint Types by 72-Hour SLA Breach Rate (%)", fontsize=12, fontweight="bold")
ax.set_xlabel("% Valid Closed Tickets > 72 Hours")
ax.set_ylabel("")
ax.set_xlim(0, 105)

plt.tight_layout()
plt.savefig("images/complaint_bottlenecks.png", dpi=300)
plt.close()

# 6. Chart 3: Monthly Volume Trend by Borough
fig, ax = plt.subplots(figsize=(11, 5))
top_boroughs = monthly.groupby("borough")["total_tickets"].sum().nlargest(5).index
m_plot = monthly[monthly["borough"].isin(top_boroughs)].sort_values("created_month")

sns.lineplot(data=m_plot, x="created_month", y="total_tickets", hue="borough", marker="o", linewidth=2, ax=ax)
ax.set_title("Monthly NYC 311 Service Request Volume by Borough (Nov 2020 – Oct 2021)", fontsize=12, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Total Tickets")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Borough", bbox_to_anchor=(1.02, 1), loc="upper left")

plt.tight_layout()
plt.savefig("images/monthly_borough_trend.png", dpi=300)
plt.close()

print("\nSaved enriched CSV and 3 charts to images/ successfully!")
