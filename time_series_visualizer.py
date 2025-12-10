import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# -------------------------------------------------
# Import and clean data
# -------------------------------------------------
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=["date"], index_col="date")

# Filter out top and bottom 2.5%
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# -------------------------------------------------
# Line Plot
# -------------------------------------------------
def draw_line_plot():
    # Create a copy
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(16, 5))
    ax.plot(df_line.index, df_line['value'], color='red', linewidth=1)

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.savefig('line_plot.png')
    return fig


# -------------------------------------------------
# Bar Plot
# -------------------------------------------------
def draw_bar_plot():
    # Copy data
    df_bar = df.copy()

    # Extract year & month
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # Group and average
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Sort months in correct order
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    df_bar = df_bar[month_order]

    # Plot
    fig = df_bar.plot(kind='bar', figsize=(12, 10)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    fig.savefig('bar_plot.png')
    return fig


# -------------------------------------------------
# Box Plot
# -------------------------------------------------
def draw_box_plot():
    # Prepare data
    df_box = df.copy()

    df_box.reset_index(inplace=True)
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')

    # Month order
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    # Draw the plots
    fig, axes = plt.subplots(1, 2, figsize=(18, 6))

    # Year-wise box plot
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot
    sns.boxplot(
        x='month', y='value', data=df_box,
        ax=axes[1], order=month_order
    )
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.savefig('box_plot.png')
    return fig
