# RAG Pipeline Evaluation Template

## Evaluation Methodology

For Task 3, evaluate your RAG system using the following template.

### Test Questions

Create 5-10 representative questions covering:
- Different product categories
- Various issue types
- Different query complexities
- Edge cases

### Evaluation Table

| # | Question | Generated Answer | Retrieved Source(s) | Quality Score (1-5) | Comments/Analysis |
|---|----------|------------------|---------------------|---------------------|-------------------|
| 1 | Why are people unhappy with Credit Cards? | [Your answer] | [Top source excerpt] | 4 | Answer is accurate and grounded in sources. Could be more specific about billing issues. |
| 2 | What are the most common issues with Personal Loans? | [Your answer] | [Top source excerpt] | 5 | Excellent response with clear patterns identified from complaints. |
| 3 | ... | ... | ... | ... | ... |

### Quality Scoring Rubric

**5 - Excellent**
- Answer is accurate and comprehensive
- Clearly grounded in retrieved sources
- Addresses the question directly
- Provides actionable insights

**4 - Good**
- Answer is mostly accurate
- Reasonably grounded in sources
- Addresses the question
- Minor improvements possible

**3 - Satisfactory**
- Answer is somewhat accurate
- Loosely connected to sources
- Partially addresses question
- Needs refinement

**2 - Poor**
- Answer has factual issues
- Weak connection to sources
- Doesn't fully address question
- Significant improvements needed

**1 - Inadequate**
- Answer is inaccurate or irrelevant
- Not grounded in sources
- Fails to address question
- Major problems

### Analysis Questions

1. **Retrieval Quality**
   - Are the retrieved chunks relevant to the question?
   - Do they contain the information needed to answer?
   - Is the top-k value appropriate?

2. **Generation Quality**
   - Does the LLM use the retrieved context effectively?
   - Are answers hallucinating information not in sources?
   - Is the tone and style appropriate?

3. **Overall Performance**
   - What patterns work well?
   - What types of questions struggle?
   - What improvements would help most?

### Example Completed Entry

**Question:** "Why are people unhappy with Credit Cards?"

**Generated Answer:**
"Based on customer complaints, the main issues with credit cards include: (1) Billing disputes and unexpected charges, (2) High interest rates and APR changes, (3) Difficulty resolving fraudulent transactions, and (4) Poor customer service response times. Many customers report frustration with unauthorized charges taking weeks to investigate."

**Retrieved Sources:**
1. "I noticed unauthorized charges on my credit card statement totaling $500. I called the company immediately but they said it would take 45 days to investigate..." (Score: 0.89)
2. "My APR was suddenly increased from 15.9% to 24.9% without proper notice. When I called to complain..." (Score: 0.86)

**Quality Score:** 5

**Analysis:**
Excellent response that identifies clear patterns from the retrieved sources. The answer is specific, actionable, and directly grounded in customer narratives. The retrieval scores are high, indicating good semantic matching. The answer provides value to stakeholders by highlighting the top complaint categories.
