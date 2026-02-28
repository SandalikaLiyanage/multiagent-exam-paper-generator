"""
Past paper loader: parses extracted past-paper text into structured JSON
representing exam structure, questions, sub-parts, and mark allocations.
Also provides a reference schema for new exam generation.
"""
import json
from pathlib import Path
from typing import Optional

from src.config import (
    
    SWR_PAST_PAPERS_PARSED,
    TOTAL_MARKS,
    NUM_QUESTIONS,
    MARKS_PER_QUESTION,
    EXAM_DURATION
)

# ── Structured past paper (2021-2022) — manually parsed ──────────────────────
# Only this paper had extractable digital text.

ALL_PAST_PAPERS = [
    # ── Paper 1: 2021-2022 ────────────────────────────────────────
    {
        "year": "2021-2022",
        "module_code": "SENG 44212",
        "module_name": "Software Safety and Reliability",
        "university": "University of Kelaniya",
        "faculty"
        : "Faculty of Science",
        "degree": "BSc (Honours) in Software Engineering",
        "level": "4 (Honours)",
        "semester": "Semester II", # [cite: 5]
        "duration": "2 hours", # [cite: 10]
        "instructions": "Answer ALL questions. Total marks: 100.", # [cite: 11]
        "total_marks": 100,
        "questions": [
            {
                "number": 1, # [cite: 12]
                "total_marks": 25, # [cite: 30]
                "parts": [
                    {
                        "part": "a",
                        "marks": 10, # [cite: 14]
                        "bloom_level": "Understand",
                        "topic": "Dependability properties",
                        "text": "Explain 05 properties of dependability", # [cite: 13]
                    },
                    {
                        "part": "b",
                        "marks": 6, # [cite: 16]
                        "bloom_level": "Understand",
                        "topic": "Importance of dependability",
                        "text": "Explain 02 factors why dependability is important", # [cite: 15]
                    },
                    {
                        "part": "c",
                        "marks": 4, # [cite: 19]
                        "bloom_level": "Analyze",
                        "topic": "Consequences of failure",
                        "text": "If dependability is not achieved, explain the consequences that could occur through it for a business/organisations.", # [cite: 17, 18]
                    },
                    {
                        "part": "d",
                        "marks": 5, # [cite: 22]
                        "bloom_level": "Analyze",
                        "topic": "Cost vs Dependability",
                        "text": "Based on the following graph, explain in detail how cost and dependability behave with each other.", # [cite: 20, 21]
                    },
                ],
            },
            {
                "number": 2, # [cite: 31]
                "total_marks": 25, # [cite: 37]
                "parts": [
                    {
                        "part": "a",
                        "marks": 3, # [cite: 33]
                        "bloom_level": "Understand",
                        "topic": "Sociotechnical systems",
                        "text": "Briefly explain what sociotechnical systems are and provide components for technical and non-technical areas.", # [cite: 32, 33]
                    },
                    {
                        "part": "b",
                        "marks": 10, # [cite: 34]
                        "bloom_level": "Understand",
                        "topic": "Sociotechnical system layers",
                        "text": "Out of the 7 layers of a sociotechnical system, explain 5 layers with their respective activities.", # [cite: 34]
                    },
                    {
                        "part": "c",
                        "marks": 12, # [cite: 36]
                        "bloom_level": "Apply",
                        "topic": "Regulations and compliance",
                        "text": "Regulations and Compliance How does this topic be applicable for an organisation and its products or services, explain in detail with examples.", # [cite: 35]
                    },
                ],
            },
            {
                "number": 3, # [cite: 38]
                "total_marks": 25, # [cite: 49]
                "parts": [
                    {
                        "part": "a",
                        "marks": 3, # [cite: 40]
                        "bloom_level": "Remember",
                        "topic": "Redundancy and diversity",
                        "text": "What is Redundancy and Diversity?", # [cite: 39]
                    },
                    {
                        "part": "b",
                        "marks": 1, # [cite: 43]
                        "bloom_level": "Evaluate",
                        "topic": "Dependable software",
                        "text": "What is more important from Redundancy and Diversity to achieve dependable software?", # [cite: 41, 42]
                    },
                    {
                        "part": "c",
                        "marks": 12, # [cite: 45]
                        "bloom_level": "Understand",
                        "topic": "Fault-Error-Failure model",
                        "text": "Explain the Fault-Error-Failure Model in details with its actions", # [cite: 44]
                    },
                    {
                        "part": "d",
                        "marks": 9, # [cite: 48]
                        "bloom_level": "Apply",
                        "topic": "Improving dependability",
                        "text": "How can we improve software dependability with Fault avoidance, detection/ correction and tolerance?", # [cite: 46, 47]
                    },
                ],
            },
            {
                "number": 4, # [cite: 50]
                "total_marks": 25, # [cite: 63]
                "parts": [
                    {
                        "part": "a",
                        "marks": 6, # [cite: 52]
                        "bloom_level": "Understand",
                        "topic": "Availability and reliability",
                        "text": "Explain in detail what is availability and reliability for a system.", # [cite: 51]
                    },
                    {
                        "part": "b",
                        "marks": 2, # [cite: 54]
                        "bloom_level": "Remember",
                        "topic": "Functional reliability requirements",
                        "text": "What are the four types of functional reliability requirements?", # [cite: 53]
                    },
                    {
                        "part": "c",
                        "marks": 5, # [cite: 56]
                        "bloom_level": "Understand",
                        "topic": "Safety-critical systems",
                        "text": "What is a safety critical system and explain its two classes.", # [cite: 55]
                    },
                    {
                        "part": "d",
                        "marks": 1, # [cite: 58]
                        "bloom_level": "Analyze",
                        "topic": "Hazard and accident",
                        "text": "Can a Hazard be identified as an accident?", # [cite: 57]
                    },
                    {
                        "part": "e",
                        "marks": 6, # [cite: 60]
                        "bloom_level": "Remember",
                        "topic": "Security dimensions",
                        "text": "Mention the security Dimensions in security engineering and explain them.", # [cite: 59]
                    },
                    {
                        "part": "f",
                        "marks": 5, # [cite: 62]
                        "bloom_level": "Understand",
                        "topic": "Risk assessment",
                        "text": "Briefly explain what risk assessment is and mention its three strategies.", # [cite: 61]
                    },
                ],
            },
        ],
    },
  # ── Paper 2: 2020-2021 ────────────────────────────────────────────────
    {
    "year": "2020/2021",
    "module_code": "SENG 44212",
    "module_name": "Software Safety and Reliability",
    "university": "University of Kelaniya",
    "faculty": "Faculty of Science",
    "degree": "BSc (Honours) in Software Engineering",
    "semester": "Semester II",
    "duration": "2 hours",
    "instructions": "Answer Four (04) Questions only. Each question carries equal marks.",
    "total_marks": 50,
    "questions": [
        {
            "number": 1,
            "total_marks": 10,
            "parts": [
                {
                    "part": "i",
                    "marks": 1,
                    "bloom_level": "Remember",
                    "topic": "Dependability definition",
                    "text": "Define the dependability of a system."
                },
                {
                    "part": "ii",
                    "marks": 1,
                    "bloom_level": "Understand",
                    "topic": "Importance of dependability",
                    "text": "Why is the dependability of a system more important than functionalities of a system?"
                },
                {
                    "part": "iii",
                    "marks": 4,
                    "bloom_level": "Apply",
                    "topic": "Critical dependability properties",
                    "text": "For the following systems, suggest the most critical property of dependability. Briefly define the property suggested: A. An internet-based personal finance management system; B. A directional control system used in a satellite launch vehicle; C. A computer-controlled scalpel (a small blade) used in a keyhole surgery; D. An internet server provided by an ISP with thousands of customers."
                },
                {
                    "part": "iv",
                    "marks": 2,
                    "bloom_level": "Understand",
                    "topic": "Redundancy and Diversity",
                    "text": "Explain 'Redundancy' and 'Diversity' within the context of dependable systems by giving an example for each."
                },
                {
                    "part": "v",
                    "marks": 2,
                    "bloom_level": "Analyze",
                    "topic": "Cost vs Dependability",
                    "text": "The following graph shows the relationship between costs and incremental improvements in dependability. Briefly explain two factors that contribute to the shape of the curve."
                }
            ]
        },
        {
            "number": 2,
            "total_marks": 10,
            "parts": [
                {
                    "part": "i",
                    "marks": 1,
                    "bloom_level": "Understand",
                    "topic": "Fault-Error-Failure model",
                    "text": "Briefly explain the Fault-Error-Failure model."
                },
                {
                    "part": "ii",
                    "marks": 1,
                    "bloom_level": "Understand",
                    "topic": "Perceived Reliability",
                    "text": "'Perceived Reliability' is more important in practice than the reliability achieved by complying with the specification. Explain with the use of a suitable diagram why perceived reliability is different from user to user."
                },
                {
                    "part": "iii",
                    "marks": 2,
                    "bloom_level": "Apply",
                    "topic": "Reliability metrics",
                    "text": "Write the most appropriate reliability metric for each of the following systems: A. A system to control braking in a car; B. A system that monitors patients in a hospital intensive care unit; C. A word processor; D. A management report generator."
                },
                {
                    "part": "iv",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Fault-tolerant architectures",
                    "text": "Pick two of the following fault-tolerant architectures and briefly explain them by drawing high-level schematic diagrams: A. Protection System Architecture; B. Self-Monitoring Architecture; C. N-version Programming."
                },
                {
                    "part": "v",
                    "marks": 2,
                    "bloom_level": "Remember",
                    "topic": "Programming guidelines",
                    "text": "Of the 8 universal guidelines that are accepted as good programming practices, list any two guidelines and briefly describe them."
                }
            ]
        },
        {
            "number": 3,
            "total_marks": 10,
            "parts": [
                {
                    "part": "i",
                    "marks": 1,
                    "bloom_level": "Understand",
                    "topic": "Safety-critical systems",
                    "text": "Briefly explain 'Safety-critical systems'."
                },
                {
                    "part": "ii",
                    "marks": 2,
                    "bloom_level": "Remember",
                    "topic": "Safety software classes",
                    "text": "Define the two classes of safety-critical software by giving an example for each."
                },
                {
                    "part": "iii",
                    "marks": 1,
                    "bloom_level": "Understand",
                    "topic": "Agile in safety-critical",
                    "text": "Briefly explain why it is hard to follow agile practices in the development of safety-critical systems."
                },
                {
                    "part": "iv",
                    "marks": 3,
                    "bloom_level": "Apply",
                    "topic": "Hazard identification",
                    "text": "Identify three hazards that may arise in an insulin pump system and mention which class of hazards they belong to."
                },
                {
                    "part": "v",
                    "marks": 3,
                    "bloom_level": "Create",
                    "topic": "Safety code modification",
                    "text": "The code given [for a door-locking mechanism] is unsafe due to a few reasons. Suggest three ways it should be modified to make it safe."
                }
            ]
        },
        {
            "number": 4,
            "total_marks": 10,
            "parts": [
                {
                    "part": "i",
                    "marks": 3,
                    "bloom_level": "Remember",
                    "topic": "Security dimensions",
                    "text": "List and briefly describe the 3 security dimensions that should be considered in secure systems engineering."
                },
                {
                    "part": "ii",
                    "marks": 1,
                    "bloom_level": "Analyze",
                    "topic": "Security vs Safety",
                    "text": "Briefly explain why security is considered a more challenging problem than safety in a system."
                },
                {
                    "part": "iii",
                    "marks": 2,
                    "bloom_level": "Apply",
                    "topic": "Security asset analysis",
                    "text": "For the e-commerce scenario provided, identify an asset, a vulnerability, an attack, and a control for the business' e-commerce system."
                },
                {
                    "part": "iv",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Security design guidelines",
                    "text": "Given the set of 10 security design guidelines, write short notes on 4 guidelines of your preference."
                }
            ]
        },
        {
            "number": 5,
            "total_marks": 10,
            "parts": [
                {
                    "part": "i",
                    "marks": 2,
                    "bloom_level": "Analyze",
                    "topic": "System Security vs Cybersecurity",
                    "text": "Briefly differentiate between 'System Security' and 'Cybersecurity'."
                },
                {
                    "part": "ii",
                    "marks": 2,
                    "bloom_level": "Understand",
                    "topic": "Swiss Cheese Model",
                    "text": "Explain the Swiss Cheese Model of System Failure in the context of Resilience Engineering by drawing a high-level schematic diagram."
                },
                {
                    "part": "iii",
                    "marks": 2,
                    "bloom_level": "Apply",
                    "topic": "Defense in depth",
                    "text": "As suggested by the Swiss Cheese Model, list two strategies for defense in depth and thereby to increase system resilience."
                },
                {
                    "part": "iv",
                    "marks": 4,
                    "bloom_level": "Remember",
                    "topic": "4 R's of Resilience",
                    "text": "In the context of Resilience Engineering, there are four resilience activities that are involved in the detection of and recovery from system problems (The 4 R's). List and briefly describe them."
                }
            ]
        }
    ]
},
    # ── Paper 3: 2018-2019 ──────
    {
    "year": "2018/2019",
    "module_code": "SENG 42212",
    "module_name": "Software Safety and Reliability",
    "university": "University of Kelaniya",
    "faculty": "Faculty of Science",
    "degree": "BSc (Honours) in Software Engineering",
    "semester": "Semester II",
    "duration": "2 hours",
    "instructions": "Answer ONLY FOUR (04) Questions. Each Question Carries Equal Marks.",
    "total_marks": 125,
    "questions": [
        {
            "number": 1,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 12.5,
                    "bloom_level": "Understand",
                    "topic": "Resilience Engineering process",
                    "text": "The resilience of a system can be explained as 'How well that system can maintain the continuity of its critical services in the presence of disruptive events, such as equipment failure and Cyber attacks'. In this context, Resilience Engineering process could be considered as a process with following illustrated activities. Explain each of those with appropriate examples from a familiar business domain: Recognition, Resistance, Recovery, Reinstatement."
                },
                {
                    "part": "b",
                    "marks": 12.5,
                    "bloom_level": "Apply",
                    "topic": "Organizational Resilience",
                    "text": "Making suitable references to possible business cases explain 'Organizational Resilience' under the following four (04) major characteristics: i. The ability to respond, ii. The ability to monitor, iii. The ability to anticipate and iv. The ability to learn."
                }
            ]
        },
        {
            "number": 2,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 12.5,
                    "bloom_level": "Understand",
                    "topic": "Dependability levels",
                    "text": "The dependability of a system is a property of the system that reflects the user’s degree of trust in the system. Explain in detail the three levels of dependability that should be achieved in a system."
                },
                {
                    "part": "b",
                    "marks": 12.5,
                    "bloom_level": "Analyze",
                    "topic": "Dependability properties",
                    "text": "Differentiate and explain the following properties of dependability: i. Availability, ii. Reliability, iii. Safety, iv. Security, v. Resilience."
                }
            ]
        },
        {
            "number": 3,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 8,
                    "bloom_level": "Understand",
                    "topic": "Safety-critical systems",
                    "text": "Briefly explain 'Safety-critical systems' and explain two (02) classes of safety-critical software with examples."
                },
                {
                    "part": "b",
                    "marks": 9,
                    "bloom_level": "Analyze",
                    "topic": "Hazard Analysis",
                    "text": "Hazard analysis is a systematic process for identifying and evaluating hazards. Explain the three (03) steps of hazard analysis: i. Hazard identification, ii. Hazard assessment, iii. Hazard control."
                },
                {
                    "part": "c",
                    "marks": 8,
                    "bloom_level": "Apply",
                    "topic": "Fault Tree Analysis",
                    "text": "Fault tree analysis is a top-down approach to failure analysis. Explain the process of creating a fault tree with an example."
                }
            ]
        },
        {
            "number": 4,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 10,
                    "bloom_level": "Understand",
                    "topic": "Security engineering",
                    "text": "Security engineering is concerned with how to develop and maintain systems that can resist malicious attacks. Explain three (03) dimensions of security: i. Confidentiality, ii. Integrity, iii. Availability."
                },
                {
                    "part": "b",
                    "marks": 7,
                    "bloom_level": "Analyze",
                    "topic": "Risk Management",
                    "text": "Prepare a risk register for a given business scenario using following scales: Hazard Probability (High/Medium/Low), Accident severity (High/Medium/Low), Estimated risk (High/Medium/Low), Acceptability (Intolerable/Acceptable/ALARP). Indicate the Identified Hazard Category and give a justification for your selections."
                },
                {
                    "part": "c",
                    "marks": 8,
                    "bloom_level": "Understand",
                    "topic": "Reliability engineering concepts",
                    "text": "Select three (03) concepts in reliability engineering out of ones listed below and explain them: i. N-version Programming, ii. Protection system architecture, iii. Self-monitoring architecture, iv. Fault tree analysis, v. Model checking, vi. Formal verification."
                }
            ]
        },
        {
            "number": 5,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Redundancy and Diversity",
                    "text": "Explain and elaborate 'Redundancy' and 'Diversity' within the context of dependability of a business information system."
                },
                {
                    "part": "b",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Sociotechnical Systems",
                    "text": "Holistic system design is fundamental in achieving dependable systems. Sketch and explain in short layers of Socio-Technical Systems (STS) Stack demarking coverages of Systems Engineering and Software Engineering introduce each layer in short."
                },
                {
                    "part": "c",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Dependability Economics",
                    "text": "Introduce Dependability Economics together with influencing factors and give two(02) major reasons contributing for the shape of the dependability/cost curve."
                },
                {
                    "part": "d",
                    "marks": 5,
                    "bloom_level": "Analyze",
                    "topic": "Achieving dependability",
                    "text": "Explain how Redundancy and Diversity could be considered as means in achieving dependable systems."
                },
                {
                    "part": "e",
                    "marks": 5,
                    "bloom_level": "Analyze",
                    "topic": "Process diversity and redundancy",
                    "text": "Introduce pros and cons of Process diversity and Process Redundancy."
                }
            ]
        }
    ]
},
    # ── Paper 4: 2016-2017 ───
    {
    "year": "2016/2017",
    "module_code": "SENG 42632",
    "module_name": "Software Safety and Reliability",
    "university": "University of Kelaniya",
    "faculty": "Faculty of Science",
    "degree": "BSc (Honours) in Software Engineering",
    "semester": "Semester II",
    "duration": "3 hours",
    "instructions": "Answer ALL FOUR Questions. Each Question Carries Equal Marks.",
    "total_marks": 100,
    "questions": [
        {
            "number": 1,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Importance of dependability",
                    "text": "Explain briefly the importance of dependability of a system."
                },
                {
                    "part": "b",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Sociotechnical Systems",
                    "text": "Holistic system design is fundamental in achieving dependable systems. Sketching the layers of Sociotechnical Systems (STS) stack by demarking coverage of Systems Engineering and Software Engineering introduce each layer in short."
                },
                {
                    "part": "c",
                    "marks": 5,
                    "bloom_level": "Analyze",
                    "topic": "Dependability Economics",
                    "text": "What is Dependability Economics together with influencing factors? What are the two (02) major reasons contributing for the shape of the Cost vs Dependability curve?"
                },
                {
                    "part": "d",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Redundancy and Diversity",
                    "text": "Explain how Redundancy and Diversity could be considered as means in achieving dependable systems."
                },
                {
                    "part": "e",
                    "marks": 5,
                    "bloom_level": "Analyze",
                    "topic": "Process Diversity and Redundancy",
                    "text": "Introduce pros and cons of Process Diversity and Process Redundancy."
                }
            ]
        },
        {
            "number": 2,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Reliability metrics",
                    "text": "'Engineering depends heavily on metrics' is even valid not only for Software Engineering but also to sub-discipline, Reliability. Explain major reliability metrics (POFOD, ROCOF, MTTF and AVAIL)."
                },
                {
                    "part": "b",
                    "marks": 10,
                    "bloom_level": "Analyze",
                    "topic": "Availability and Reliability Requirements",
                    "text": "Availability and Reliability requirements are part of non-functional requirements. Differentiate them with examples and show how they are related."
                },
                {
                    "part": "c",
                    "marks": 10,
                    "bloom_level": "Understand",
                    "topic": "Reliability and Availability Specification",
                    "text": "Explain in detail the specification of reliability and availability."
                }
            ]
        },
        {
            "number": 3,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Security Engineering",
                    "text": "Explain in detail the importance of security engineering in achieving dependable software systems."
                },
                {
                    "part": "b",
                    "marks": 10,
                    "bloom_level": "Analyze",
                    "topic": "Security Asset Analysis",
                    "text": "Taking a familiar domain for each category, identify an asset, vulnerability, threat, and control for the scenario and show how risk can be identified and assessed."
                },
                {
                    "part": "c",
                    "marks": 10,
                    "bloom_level": "Remember",
                    "topic": "Security Design Guidelines",
                    "text": "Security guidelines can be used to identify security design requirements. Briefly explain the following guidelines: i. Base security on an explicit security policy, ii. Avoid a single point of failure, iii. Fail securely, iv. Balance security and usability, v. Log user actions, vi. Use redundancy and diversity to reduce risk, vii. Specify the format of all system inputs, viii. Compartmentalize your assets, ix. Design for deployment, x. Design for recoverability."
                }
            ]
        },
        {
            "number": 4,
            "total_marks": 25,
            "parts": [
                {
                    "part": "a",
                    "marks": 6,
                    "bloom_level": "Understand",
                    "topic": "Safety-Critical Systems",
                    "text": "What are critical systems? Explain them with examples and make differentiation between primary and secondary safety critical systems."
                },
                {
                    "part": "b",
                    "marks": 13,
                    "bloom_level": "Apply",
                    "topic": "Hazard Analysis and Assessment",
                    "text": "Hazard Avoidance is a fundamental factor in Safety Engineering and Hazard Assessment is also important in order to get classified potential risks that may encounter. Taking an example from a familiar domain for each category (Physical, Electrical, Biological and Service Failure Hazards) complete the table [Hazard Probability, Accident Severity, Estimated Risk, Acceptability] and give a justification for your selections."
                },
                {
                    "part": "c",
                    "marks": 6,
                    "bloom_level": "Understand",
                    "topic": "Reliability Engineering Concepts",
                    "text": "Select three (03) concepts in reliability engineering out of the ones listed below and explain them: i. N-version Programming, ii. Protection system architecture, iii. Self-monitoring architecture, iv. Fault tree analysis, v. Model checking, vi. Formal verification."
                }
            ]
        }
    ]
}
]
def get_exam_schema() -> dict:
    """
    Return the canonical exam schema that agents should follow
    when generating new exam papers.
    """
    return {
        "total_marks": TOTAL_MARKS,
        "num_questions": NUM_QUESTIONS,
        "marks_per_question": MARKS_PER_QUESTION,
        "duration": EXAM_DURATION,
        "instructions": "Answer ALL questions.",
        "question_structure": {
            "each_question_has": "2-4 sub-parts (a, b, c, ...)",
            "marks_pattern": "Sub-parts typically 5, 6-8, or 10-12 marks",
            "bloom_distribution": (
                "Mix of Remember/Understand (low), Apply/Analyze (mid), "
                "Evaluate/Create (high) across the paper"
            ),
            "style_notes": [
                "Lower-mark parts: definitions, explanations, comparisons",
                "Mid-mark parts: analysis, discussion, worked examples",
                "Higher-mark parts: scenario-based, design tasks, critical evaluation",
            ],
        },
    }


def get_past_paper_questions(max_questions: Optional[int] = None) -> list[dict]:
    """
    Return all past paper questions as a flat list for reference.
    Aggregates across ALL past papers.

    Args:
        max_questions: Limit number of questions returned (None = all)
    """
    questions = []
    for paper in ALL_PAST_PAPERS:
        for q in paper["questions"]:
            for part in q["parts"]:
                # Skip placeholders
                if "PLACEHOLDER" in part.get("text", ""):
                    continue
                questions.append({
                    "year": paper["year"],
                    "question_number": q["number"],
                    "part": part["part"],
                    "marks": part["marks"],
                    "bloom_level": part["bloom_level"],
                    "topic": part["topic"],
                    "text": part["text"],
                })

    if max_questions:
        return questions[:max_questions]
    return questions


def get_topic_distribution() -> dict[str, int]:
    """
    Analyze ALL past papers to understand topic distribution
    (total marks per topic across all papers).
    """
    topic_marks: dict[str, int] = {}
    for paper in ALL_PAST_PAPERS:
        for q in paper["questions"]:
            for part in q["parts"]:
                if "PLACEHOLDER" in part.get("text", ""):
                    continue
                topic = part["topic"]
                topic_marks[topic] = topic_marks.get(topic, 0) + part["marks"]
    return topic_marks


def get_bloom_distribution() -> dict[str, int]:
    """
    Analyze ALL past papers to understand Bloom's taxonomy distribution.
    Returns total marks per Bloom's level across all papers.
    """
    bloom_marks: dict[str, int] = {}
    for paper in ALL_PAST_PAPERS:
        for q in paper["questions"]:
            for part in q["parts"]:
                if "PLACEHOLDER" in part.get("text", ""):
                    continue
                level = part["bloom_level"]
                bloom_marks[level] = bloom_marks.get(level, 0) + part["marks"]
    return bloom_marks


def get_papers_summary() -> str:
    """
    Return a text summary of all past papers for use in agent prompts.
    Shows which topics appear, how marks are distributed, etc.
    """
    lines = []
    for paper in ALL_PAST_PAPERS:
        lines.append(f"\n--- {paper['year']} ---")
        for q in paper["questions"]:
            for part in q["parts"]:
                if "PLACEHOLDER" in part.get("text", ""):
                    lines.append(
                        f"  Q{q['number']}({part['part']}) [{part['marks']}m] "
                        f"[{part['bloom_level']}] {part['topic']} — (not yet entered)"
                    )
                else:
                    text_preview = part["text"][:80] + "..." if len(part["text"]) > 80 else part["text"]
                    lines.append(
                        f"  Q{q['number']}({part['part']}) [{part['marks']}m] "
                        f"[{part['bloom_level']}] {part['topic']} — {text_preview}"
                    )
    return "\n".join(lines)


def get_all_question_texts() -> list[str]:
    """
    Return just the question text strings (for embedding/similarity comparison).
    Skips placeholders.
    """
    texts = []
    for paper in ALL_PAST_PAPERS:
        for q in paper["questions"]:
            for part in q["parts"]:
                text = part.get("text", "")
                if text and "PLACEHOLDER" not in text:
                    texts.append(text)
    return texts


def validate_papers() -> dict:
    """
    Check all entered past papers for completeness and correctness.
    Returns a validation report.
    """
    report = {
        "total_papers": len(ALL_PAST_PAPERS),
        "complete_papers": 0,
        "total_questions_entered": 0,
        "placeholder_count": 0,
        "issues": [],
    }

    for paper in ALL_PAST_PAPERS:
        year = paper["year"]
        paper_complete = True
        paper_total_marks = 0

        for q in paper["questions"]:
            q_marks = 0
            for part in q["parts"]:
                if "PLACEHOLDER" in part.get("text", ""):
                    report["placeholder_count"] += 1
                    paper_complete = False
                else:
                    report["total_questions_entered"] += 1

                q_marks += part["marks"]

            if q_marks != q["total_marks"]:
                report["issues"].append(
                    f"{year} Q{q['number']}: parts sum to {q_marks}, "
                    f"expected {q['total_marks']}"
                )

            paper_total_marks += q["total_marks"]

        if paper_total_marks != paper.get("total_marks", 100):
            report["issues"].append(
                f"{year}: questions sum to {paper_total_marks}, "
                f"expected {paper.get('total_marks', 100)}"
            )

        if paper_complete:
            report["complete_papers"] += 1

    return report


def save_parsed_papers():
    """Save all parsed past papers as JSON files."""
    SWR_PAST_PAPERS_PARSED.mkdir(parents=True, exist_ok=True)

    for paper in ALL_PAST_PAPERS:
        year_slug = paper["year"].replace("-", "_").replace("/", "_")
        output_path = SWR_PAST_PAPERS_PARSED / f"{year_slug}_parsed.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, indent=2, ensure_ascii=False)
        print(f"  Saved: {output_path}")

    # Save exam schema
    schema_path = SWR_PAST_PAPERS_PARSED / "exam_schema.json"
    with open(schema_path, "w", encoding="utf-8") as f:
        json.dump(get_exam_schema(), f, indent=2, ensure_ascii=False)
    print(f"  Saved: {schema_path}")


if __name__ == "__main__":
    # Validate
    print("=" * 60)
    print("  PAST PAPER VALIDATION REPORT")
    print("=" * 60)

    report = validate_papers()
    print(f"\n  Total papers:      {report['total_papers']}")
    print(f"  Complete papers:   {report['complete_papers']}")
    print(f"  Questions entered: {report['total_questions_entered']}")
    print(f"  Placeholders:      {report['placeholder_count']}")

    if report["issues"]:
        print(f"\n  Issues:")
        for issue in report["issues"]:
            print(f"    ⚠ {issue}")
    else:
        print(f"\n  ✓ No issues found")

    # Topic distribution
    print(f"\n{'─'*40}")
    print("  Topic Distribution (marks)")
    print(f"{'─'*40}")
    for topic, marks in sorted(get_topic_distribution().items(), key=lambda x: -x[1]):
        print(f"  {topic:<35} {marks:>3} marks")

    # Bloom's distribution
    print(f"\n{'─'*40}")
    print("  Bloom's Distribution (marks)")
    print(f"{'─'*40}")
    for level, marks in get_bloom_distribution().items():
        print(f"  {level:<15} {marks:>3} marks")

    # Save
    print(f"\n{'─'*40}")
    save_parsed_papers()