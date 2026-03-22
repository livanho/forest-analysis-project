# Forest Animal Analysis Tool 🌲🦉

A Python-based solution for analyzing animal populations in a forest environment. This project was developed as part of a technical interview for an environmental research firm.

## 📋 Problem Statement
Given an array of animal names (strings), identify and return the total count of animals that possess exactly four legs. The solution must handle diverse animal types, case sensitivity, and unexpected inputs.

## 🛠️ Implementation Details
- **Data Structure**: Uses a **Hash Map (Dictionary)** for leg-count lookups. This ensures that the logic for "what an animal is" is separated from "how we count them."
- **Normalization**: All input strings are processed using `.strip().lower()` to ensure robustness against trailing spaces or mixed-case inputs (e.g., "Lion" vs "lion ").
- **Scalability**: The dictionary-based approach allows for easy expansion if the research team discovers new species.

## 📈 Complexity Analysis
- **Time Complexity**: **$O(n)$**, where $n$ is the number of animals in the input array. We traverse the list exactly once.
- **Space Complexity**: **$O(m)$**, where $m$ is the number of unique animal species predefined in our lookup table.

## 🧪 Testing
The solution includes a comprehensive suite of unit tests using the `unittest` framework, covering:
- **Normal Cases**: Mixed leg counts, all 4-legged, and zero 4-legged.
- **Edge Cases**: Empty input arrays, case-insensitive matching, and unknown species handling.

To run the tests:
```bash
python3 test_forest_analyzer.py