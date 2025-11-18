# Post-Quantum Thompson Cryptosystem

## Overview
This project is a research implementation of a post-quantum cryptographic system based on **Thompson’s Group F**, leveraging the algebraic properties of infinite non-abelian groups for constructing secure key transformations. The project explores the potential of Thompson group structure as a foundation for quantum-resistant encryption techniques and demonstrates symbolic variable manipulation and index-shift operations in Python.

The implementation includes algebraic transformation functions operating on symbolic elements `x_i` and producing encrypted output based on controlled exponent and index rules.

---

## Key Features
- Algebraic variable transformation engine for non-abelian group elements
- Symbolic manipulation of generators `x_i` with structured index shifting
- Basis for constructing public/private key architecture
- Exploration of post-quantum cryptographic design
- Modular Python implementation suitable for further research expansion

---

## Technologies & Skills Demonstrated
- Python 3
- Abstract algebra & group theory
- Cryptographic transformation design
- Post-quantum cryptography
- Complexity and security reasoning

---

## Project Structure
| File | Description |
|-------|-------------|
| `crypto.py` | Core transformation engine implementing algebraic operations, exponent manipulation and symbolic rewriting rules |
| `Research Notes` (PDF if applicable) | Mathematical explanation and theoretical basis of Thompson Group F cryptography |

---

## Example Usage
```python
from crypto import transform

expr = "x1 x2 x3"
result = transform(expr)
print(result)

