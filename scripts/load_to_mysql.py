import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
import time

# ── CONFIG ──────────────────────────────────────────────────
load_dotenv()

DB_USER     = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST     = os.getenv("DB_HOST")
DB_PORT     = int(os.getenv("DB_PORT", 3306))
DB_NAME     = "credit_risk"
# ────────────────────────────────────────────────────────────

def create_db(engine_base):
    with engine_base.connect() as conn:
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"))
        conn.commit()
    print(f"  ✅ Database '{DB_NAME}' ready.")

def load_applicants(engine):
    print("Loading scored_applicants...")
    df = pd.read_csv("data/scored_applicants.csv")

    # Add risk order for Power BI sorting
    risk_order_map = {'Very Poor': 1, 'Fair': 2, 'Good': 3, 'Very Good': 4, 'Exceptional': 5}
    df['risk_order'] = df['risk_tier'].map(risk_order_map)

    t0 = time.time()
    df.to_sql("applicants", con=engine, if_exists="replace",
              index=False, chunksize=5000, method="multi")
    print(f"  Loaded in {time.time()-t0:.1f}s — {len(df):,} rows")

    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE applicants ADD INDEX idx_default (is_default)"))
        conn.execute(text("ALTER TABLE applicants ADD INDEX idx_risk (risk_tier(20))"))
        conn.execute(text("ALTER TABLE applicants ADD INDEX idx_score (credit_score)"))
        conn.execute(text("ALTER TABLE applicants ADD INDEX idx_decision (loan_decision(10))"))
        conn.commit()
    print("  Indexes created.")

def load_model_metrics(engine):
    print("Loading model_metrics...")
    df = pd.read_csv("data/model_metrics.csv")
    df.to_sql("model_metrics", con=engine, if_exists="replace", index=False)
    print(f"  ✅ model_metrics: {len(df)} rows")

def load_business_impact(engine):
    print("Loading business_impact...")
    impact = pd.DataFrame([
        {'metric': 'Total Applicants',        'value': 117411},
        {'metric': 'Default Rate (%)',         'value': 6.93},
        {'metric': 'Approved Loans',           'value': 85846},
        {'metric': 'Rejected Loans',           'value': 31565},
        {'metric': 'Defaults Caught',          'value': 1240},
        {'metric': 'Recall (%)',               'value': 76.2},
        {'metric': 'Losses Avoided ($)',       'value': 55800000},
        {'metric': 'Revenue Lost ($)',         'value': 30200000},
        {'metric': 'Losses Incurred ($)',      'value': 17400000},
        {'metric': 'Net Benefit ($)',          'value': 6590000},
    ])
    impact.to_sql("business_impact", con=engine, if_exists="replace", index=False)
    print(f"  ✅ business_impact: {len(impact)} rows")

def load_tier_summary(engine):
    print("Loading tier_summary...")
    tier = pd.DataFrame([
        {'risk_tier': 'Very Poor',   'risk_order': 1, 'applicants': 23902, 'default_rate': 24.9, 'avg_score': 484},
        {'risk_tier': 'Fair',        'risk_order': 2, 'applicants': 19449, 'default_rate': 5.9,  'avg_score': 628},
        {'risk_tier': 'Good',        'risk_order': 3, 'applicants': 18149, 'default_rate': 2.8,  'avg_score': 708},
        {'risk_tier': 'Very Good',   'risk_order': 4, 'applicants': 28976, 'default_rate': 1.4,  'avg_score': 775},
        {'risk_tier': 'Exceptional', 'risk_order': 5, 'applicants': 26935, 'default_rate': 0.4,  'avg_score': 817},
    ])
    tier.to_sql("tier_summary", con=engine, if_exists="replace", index=False)
    print(f"  ✅ tier_summary: {len(tier)} rows")

def verify(engine):
    with engine.connect() as conn:
        total = conn.execute(text("SELECT COUNT(*) FROM applicants")).scalar()
        defaults = conn.execute(text("SELECT COUNT(*) FROM applicants WHERE is_default = 1")).scalar()
        tiers = conn.execute(text("""
            SELECT risk_tier, COUNT(*) as cnt,
                   ROUND(AVG(credit_score), 0) as avg_score,
                   ROUND(AVG(is_default)*100, 2) as default_rate
            FROM applicants
            GROUP BY risk_tier, risk_order
            ORDER BY risk_order
        """)).fetchall()

    print(f"\n✅ Verification:")
    print(f"   Total applicants : {total:,}")
    print(f"   Default cases    : {defaults:,} ({defaults/total*100:.2f}%)")
    print(f"\n   {'Risk Tier':<14} {'Count':>8} {'Avg Score':>10} {'Default Rate':>13}")
    print(f"   {'─'*48}")
    for row in tiers:
        print(f"   {row[0]:<14} {row[1]:>8,} {row[2]:>10.0f} {row[3]:>12.2f}%")

if __name__ == "__main__":
    base_engine = create_engine(
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/"
    )
    create_db(base_engine)

    engine = create_engine(
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    load_applicants(engine)
    load_model_metrics(engine)
    load_business_impact(engine)
    load_tier_summary(engine)
    verify(engine)

    print("\n✅ Pipeline complete. Ready to connect from Power BI.")