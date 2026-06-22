from src.retrieve import search
import pandas as pd
import time
import re
import math

TEST_CASES = [

    # =========================
    # HR POLICY
    # =========================

    {"question":"How much maternity leave do employees receive?","expected":"26 weeks"},
    {"question":"How many sick leave days do employees receive annually?","expected":"15 days"},
    {"question":"Who approves expense reimbursements?","expected":"finance"},
    {"question":"Who approves travel reimbursements?","expected":"manager"},

    # =========================
    # COMPANY BENEFITS
    # =========================

    {"question":"Who is covered under the company health insurance plan?","expected":"full-time employees"},
    {"question":"How many remote work days are allowed per week?","expected":"3 days"},
    {"question":"What type of bonus are employees eligible for?","expected":"annual performance bonuses"},

    # =========================
    # LEAVE POLICY
    # =========================

    {"question":"How many privilege leave days are provided per year?","expected":"22 days"},
    {"question":"Who approves leave applications?","expected":"line manager"},

    # =========================
    # DKT HANDBOOK
    # =========================

    {"question":"What personnel objective encourages employee advancement?","expected":"promote from within"},
    {"question":"What type of pay practice does DKT maintain?","expected":"fair and consistent pay practice"},
    {"question":"What communication policy does DKT pursue?","expected":"open communication"},
    {"question":"What kind of workplace does DKT seek to maintain?","expected":"clean healthy and safe place to work"},
    {"question":"Is employment at DKT for a definite period?","expected":"at-will"},
    {"question":"Can employment be terminated with or without notice?","expected":"with or without notice"},
    {"question":"What act governs disability accommodation?","expected":"Americans with Disabilities Act"},
    {"question":"Is employee medical information confidential?","expected":"confidential"},
    {"question":"Where are employee medical records kept?","expected":"separate from other personnel files"},
    {"question":"What type of accommodation is available for employees with disabilities?","expected":"reasonable accommodation"},
    {"question":"Who should employees report discrimination to?","expected":"immediate supervisor"},
    {"question":"Who should harassment complaints be reported to?","expected":"Finance Controller or President"},
    {"question":"Within how many working days should a harassment finding normally be made?","expected":"10 working days"},
    {"question":"What is the maximum disciplinary action for harassment violations?","expected":"termination of employment"},
    {"question":"What workplace condition is prohibited under the substance abuse policy?","expected":"under the influence of alcohol"},
    {"question":"When are employees informed of their salary level?","expected":"when you are hired"},

    # =========================
    # EMPLOYEE HANDBOOK
    # =========================

    {"question":"What type of employer is the company?","expected":"equal opportunity employer"},
    {"question":"Does the company tolerate discrimination?","expected":"do not tolerate discrimination"},
    {"question":"What should hiring and promotion decisions be based on?","expected":"skills experience or potential"},
    {"question":"Who should employees report discriminatory actions to?","expected":"HR"},
    {"question":"Will the company retaliate against discrimination complaints?","expected":"will not retaliate"},
    {"question":"What is the first step in recruitment?","expected":"identify the need for a new job opening"},
    {"question":"What is the final step in recruitment?","expected":"make an official offer"},
    {"question":"Who should employees contact before running background checks?","expected":"HR"},
    {"question":"For which candidates should background checks generally be performed?","expected":"finalists only"},
    {"question":"What is the standard employee referral bonus?","expected":"$3000"},
    {"question":"What referral reward is offered for hiring a Data Scientist referral?","expected":"$6000"},
    {"question":"Within what period are referral rewards paid?","expected":"within a month"},
    {"question":"Who receives the referral incentive if multiple employees refer the same candidate?","expected":"first referrer"},
    {"question":"How long must a candidate not have applied before qualifying as a referral?","expected":"at least a year"},
    {"question":"When should employees be present at work?","expected":"scheduled working hours"},
    {"question":"Who should employees contact if an emergency prevents them from coming to work?","expected":"manager"},
    {"question":"What information does the company seek to protect?","expected":"confidential information"},

    # =========================
    # TRAVEL REGULATIONS
    # =========================

    {"question":"What is the name of the travel policy?","expected":"G-28 Travel Regulations"},
    {"question":"Who is the responsible officer for the travel policy?","expected":"Chief Financial Officer"},
    {"question":"What IRS rules must travel reimbursements conform to?","expected":"accountable plan"},

    # =========================
    # TESLA REPORT
    # =========================

    {"question":"What stock ticker does Tesla use?","expected":"TSLA"},
    {"question":"Where is Tesla headquartered?","expected":"Austin Texas"},
    {"question":"What form did Tesla file for fiscal year 2023?","expected":"10-K"},
    {"question":"What was Tesla's total revenue in 2023?","expected":"96.8 billion"},
    {"question":"How many vehicles did Tesla deliver in 2023?","expected":"1.8 million"},
    {"question":"What business segments does Tesla operate in?","expected":"automotive and energy generation and storage"},

    # =========================
    # NVIDIA REPORT
    # =========================

    {"question":"What was NVIDIA revenue in Fiscal 2026?","expected":"215.9 billion"},
    {"question":"What was NVIDIA gross margin in Fiscal 2026?","expected":"71.1%"},
    {"question":"What was NVIDIA operating income in Fiscal 2026?","expected":"130.4 billion"},
    {"question":"What was NVIDIA diluted earnings per share in Fiscal 2026?","expected":"4.90"},
    {"question":"By what percentage did NVIDIA revenue increase year over year?","expected":"65%"},
    {"question":"What are NVIDIA's two reportable segments?","expected":"Compute & Networking and Graphics"},
    {"question":"What was Compute & Networking revenue in Fiscal 2026?","expected":"193.5 billion"},
    {"question":"What was Graphics revenue in Fiscal 2026?","expected":"22.5 billion"},
    {"question":"Which NVIDIA market platform generated the highest revenue?","expected":"Data Center"},
    {"question":"What was Data Center revenue in Fiscal 2026?","expected":"193.7 billion"},
    {"question":"What platform was introduced for agentic AI?","expected":"Vera Rubin"},
    {"question":"How much physical AI revenue did NVIDIA report in Fiscal 2026?","expected":"6 billion"},

    # =========================
    # ARTEMIS PAPER
    # =========================

    {"question":"What does ARTEMIS stand for?","expected":"Acceleration Reconnection Turbulence and Electrodynamics of the Moon's Interaction with the Sun"},
    {"question":"How many spacecraft were repurposed for ARTEMIS?","expected":"two spacecraft"},
    {"question":"From which mission were the ARTEMIS spacecraft taken?","expected":"THEMIS"},
    {"question":"How many satellites were in the THEMIS constellation?","expected":"five satellites"},
    {"question":"In what year were the THEMIS satellites launched?","expected":"2007"},
    {"question":"What are the names of the two ARTEMIS spacecraft?","expected":"P1 and P2"},
    {"question":"Which Earth-Moon libration points were used?","expected":"L1 and L2"},
    {"question":"When did P1 enter Earth-Moon Lissajous orbit?","expected":"August 25 2010"},
    {"question":"When did P2 enter Earth-Moon Lissajous orbit?","expected":"October 22 2010"},
    {"question":"Why could the spacecraft not transfer directly to lunar orbit?","expected":"limited remaining fuel"},
    {"question":"What technique redirected the spacecraft toward the Moon?","expected":"lunar gravity assists"},

    # =========================
    # WHO REPORT
    # =========================

    {"question":"How many people were newly infected with HIV in 2024?","expected":"1.3 million"},
    {"question":"By what percentage did new HIV infections decrease from 2010?","expected":"40%"},
    {"question":"What was the global HIV incidence rate in 2024?","expected":"0.16"},
    {"question":"Which region had the highest HIV burden in 2024?","expected":"African Region"},
    {"question":"How many people developed tuberculosis globally in 2024?","expected":"10.7 million"},
    {"question":"What was the global tuberculosis incidence rate in 2024?","expected":"131"},
    {"question":"What reduction target is set by the WHO End TB Strategy?","expected":"80%"},
    {"question":"How many malaria cases occurred globally in 2024?","expected":"282 million"},
    {"question":"What was the global malaria incidence rate in 2024?","expected":"64"},
    {"question":"Which region has been malaria-free since 2015?","expected":"European Region"},
    {"question":"How many people were living with hepatitis B in 2024?","expected":"240 million"},
    {"question":"How many people were living with hepatitis C in 2024?","expected":"47 million"},
    {"question":"What does SDG stand for?","expected":"Sustainable Development Goals"},

    # =========================
    # EUROPE CLIMATE REPORT
    # =========================

    {"question":"How long did Europe's second most severe heatwave last in July 2025?","expected":"25 days"},
    {"question":"What national June temperature record was set in Slovenia?","expected":"38.4°C"},
    {"question":"Which region experienced its most severe heatwave on record in July 2025?","expected":"sub-Arctic Fennoscandia"},
    {"question":"How long did the Fennoscandia heatwave last?","expected":"21 days"},
    {"question":"Which country recorded temperatures above 50°C for the first time?","expected":"Türkiye"},
    {"question":"What was the highest temperature recorded at Silopi?","expected":"50.5°C"},
    {"question":"What percentage of Greece's population was affected by extreme heat?","expected":"85%"},
    {"question":"How many deaths were caused by wildfires in Europe during 2025?","expected":"three deaths"},
    {"question":"Approximately how many people were affected by wildfires?","expected":"500 people"},
    {"question":"Which country recorded its highest wildfire emissions in the 23-year record?","expected":"United Kingdom"},
    {"question":"How many wildfires were reported in Greece within 24 hours?","expected":"50 wildfires"},
    {"question":"Which country experienced its most destructive wildfire on record in July 2025?","expected":"Cyprus"}
]

# -------------------------
# Answer Matching
# -------------------------

def normalize(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


def answer_found(
    expected,
    doc
):

    expected = normalize(
        expected
    )

    doc = normalize(
        doc
    )

    if expected in doc:
        return True

    expected_words = set(
        expected.split()
    )

    doc_words = set(
        doc.split()
    )

    overlap = len(
        expected_words &
        doc_words
    )

    threshold = max(
        1,
        int(len(expected_words) * 0.7)
    )

    return overlap >= threshold


# -------------------------
# Recall@K
# -------------------------

def recall_at_k(
    test_cases,
    k=3
):

    hits = 0

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results[
            "documents"
        ][0]

        found = any(
            answer_found(
                case["expected"],
                doc
            )
            for doc in docs
        )

        if found:
            hits += 1

    return hits / len(test_cases)


# -------------------------
# Hit Rate
# -------------------------

def hit_rate(
    test_cases,
    k=3
):

    hits = 0

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results[
            "documents"
        ][0]

        if any(
            answer_found(
                case["expected"],
                doc
            )
            for doc in docs
        ):
            hits += 1

    return hits / len(test_cases)


# -------------------------
# MRR
# -------------------------

def mean_reciprocal_rank(
    test_cases,
    k=3
):

    rr = []

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results[
            "documents"
        ][0]

        rank = 0

        for i, doc in enumerate(
            docs,
            start=1
        ):

            if answer_found(
                case["expected"],
                doc
            ):

                rank = i
                break

        rr.append(
            1/rank if rank else 0
        )

    return sum(rr) / len(rr)

import numpy as np

def latency_metrics(
    test_cases,
    k=3
):

    times = []

    for case in test_cases:

        start = time.time()

        search(
            case["question"],
            k
        )

        end = time.time()

        times.append(
            end - start
        )

    avg = sum(times) / len(times)

    p50 = np.percentile(
        times,
        50
    )

    p95 = np.percentile(
        times,
        95
    )

    return avg, p50, p95

# -------------------------
# Detailed Evaluation
# -------------------------

def evaluate(
    test_cases,
    k=3
):

    rows = []

    failures = []

    hits = 0

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results[
            "documents"
        ][0]

        found = False

        matched_rank = None

        for rank, doc in enumerate(
            docs,
            start=1
        ):

            if answer_found(
                case["expected"],
                doc
            ):

                found = True
                matched_rank = rank
                break

        if found:
            hits += 1

        else:

            failures.append(
                {
                    "question":
                        case["question"],
                    "expected":
                        case["expected"]
                }
            )

        rows.append(
            {
                "question":
                    case["question"],

                "expected":
                    case["expected"],

                "retrieved":
                    found,

                "rank":
                    matched_rank
            }
        )

    pd.DataFrame(
        rows
    ).to_csv(
        "evaluation_results.csv",
        index=False
    )

    pd.DataFrame(
        failures
    ).to_csv(
        "failed_questions.csv",
        index=False
    )

    return hits / len(test_cases)

def ndcg(
    test_cases,
    k=3
):

    scores = []

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results["documents"][0]

        dcg = 0

        for rank, doc in enumerate(
            docs,
            start=1
        ):

            rel = int(
                case["expected"].lower()
                in doc.lower()
            )

            dcg += rel / math.log2(
                rank + 1
            )

        idcg = 1

        scores.append(
            dcg / idcg
        )

    return sum(scores) / len(scores)

def context_precision(
    test_cases,
    k=3
):

    precisions = []

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results["documents"][0]

        relevant = sum(

            case["expected"].lower()
            in doc.lower()

            for doc in docs

        )

        precisions.append(
            relevant / k
        )

    return (
        sum(precisions)
        / len(precisions)
    )
    
def context_precision(
    test_cases,
    k=3
):

    precisions = []

    for case in test_cases:

        results = search(
            case["question"],
            k
        )

        docs = results["documents"][0]

        relevant = sum(
            case["expected"].lower()
            in doc.lower()
            for doc in docs
        )

        precisions.append(
            relevant / k
        )

    return (
        sum(precisions)
        / len(precisions)
    )


# -------------------------
# Main
# -------------------------

def main():

    recall = recall_at_k(
        TEST_CASES,
        k=3
    )

    hit = hit_rate(
        TEST_CASES,
        k=3
    )

    mrr = mean_reciprocal_rank(
        TEST_CASES,
        k=3
    )

    avg_latency, p50, p95 = latency_metrics(
        TEST_CASES
        )

    accuracy = evaluate(
        TEST_CASES,
        k=3
    )
    ndcg_score = ndcg(
        TEST_CASES
    )
    
    precision = context_precision(
        TEST_CASES
    )


    print("\n===== RAG EVALUATION =====")

    print(
        f"Recall@3: {recall:.3f}"
    )
    
    print(
        f"Precision@3: {precision:.3f}"
    )

    print(
        f"Hit Rate: {hit:.3f}"
    )

    print(
        f"MRR@3: {mrr:.3f}"
    )

    print(
        f"Retrieval Accuracy: {accuracy:.3f}"
    )

    print(
        f"Average Latency: {avg_latency:.4f} sec"
    )
    
    print(
        f"P50 Latency: {p50:.4f} sec"
    )
    
    print(
        f"P95 Latency: {p95:.4f} sec"
    )
    
    print(
        f"nDCG@3: {ndcg_score:.2f}"
    )

    print(
        "\nSaved:"
    )

    print(
        "evaluation_results.csv"
    )

    print(
        "failed_questions.csv"
    )


if __name__ == "__main__":
    main()