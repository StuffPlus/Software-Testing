# Coursework Assessment: Software Testing Project

## Executive Summary

**Overall Assessment: GOOD - Well-structured testing approach with some gaps**

Your coursework demonstrates a solid understanding of software testing principles with good implementation of various testing techniques. However, there are some critical gaps that need to be addressed, particularly around the written report requirement.

---

## ✅ What You've Done Well

### 1. **Comprehensive Test Coverage (98%)**
- Excellent overall code coverage achieved
- Most source files have 100% coverage (CartItem, CustomerType, DiscountService, Product, ShoppingCart)
- Shows systematic approach to testing

### 2. **Multiple Testing Types Implemented**

#### Unit Testing
- ✅ `test_product.py` - Tests Product class in isolation
- ✅ `test_customer.py` - Tests Customer class functionality
- ✅ `test_cartitem.py` - Tests CartItem class
- ✅ Clear test names and docstrings explaining purpose

#### Integration Testing
- ✅ `test_orderservice.py` - Tests OrderService with mocked dependencies
- ✅ Uses `unittest.mock.Mock` to isolate components
- ✅ Tests interaction between OrderService, PaymentService, and InventoryService

#### End-to-End/System Testing
- ✅ `test_requirements_e2e.py` - Comprehensive E2E tests
- ✅ Tests complete workflows from cart creation to order placement
- ✅ Validates system requirements

### 3. **Testing Techniques Applied**

#### Equivalence Class Partitioning
```python
# From test_customer.py
def test_equivalence_class_customer_types(self):
    """EC Testing: Test all valid CustomerType equivalence classes"""
```
- ✅ Tests valid classes: REGULAR, PREMIUM, VIP
- ✅ Tests invalid classes: strings, None, integers, floats, lists, dicts, booleans
- ✅ Clear documentation of which equivalence class is being tested

#### Boundary Value Testing
```python
# From test_product.py
def test_boundary_stock_transitions(self):
    """BVT: Test transitions across stock boundaries (positive -> zero -> negative)"""
```
- ✅ Tests boundary conditions for stock levels (0, positive, negative)
- ✅ Tests maximum practical values
- ✅ Tests edge cases for name lengths

### 4. **Bug Detection**
You've successfully identified several bugs in the code:

#### Bug #1: OrderService Charges Pre-Discount Price
```python
# test_orderservice.py - Line 16
def test_order_charges_pre_discount_price(self):
    """OrderService.place_order uses calculate_total() instead of 
    calculate_final_price(), charging customers full price without discounts."""
```
**Location:** `src/OrderService.py`, line 15
```python
total = cart.calculate_total()  # BUG: Should be calculate_final_price()
```
**Impact:** HIGH - Customers are overcharged, not receiving their discounts

#### Bug #2: CartItem Accepts None Product
```python
# test_cartitem.py - Line 8
def test_none_product_should_fail_when_used(self):
    """Exposes lack of validation: CartItem accepts None product"""
```
**Location:** `src/CartItem.py` - Missing validation in `__init__`
**Impact:** MEDIUM - Causes AttributeError later in the flow

#### Bug #3: CartItem Accepts Negative Quantity
```python
# test_cartitem.py - Line 15
def test_negative_quantity_allows_negative_totals(self):
    """Exposes lack of quantity validation: negative quantity yields negative totals."""
```
**Location:** `src/CartItem.py` - No validation for negative quantities
**Impact:** MEDIUM - Could allow fraudulent negative-price items

#### Bug #4: Bundle Discount Logic Error
**Status:** Test is failing, indicating bug exists
```python
# test_requirements_e2e.py - Line 69
def test_req_bundle_discount_laptop_mouse(self):
```
**Expected:** 888.25, **Actual:** 950.0
**Location:** `src/DiscountService.py`, line 20-24
```python
for item in cart_items:
    if item.get_product().get_name().casefold() != "mouse".casefold():  # BUG!
```
**Problem:** Logic is inverted - should apply discount TO mouse, not to NON-mouse items

#### Bug #5: PaymentService Validation Logic Error
```python
# src/PaymentService.py - Line 5
if len(credit_card_number) != 16 and amount <= 0:  # BUG: Should be 'or' not 'and'
```
**Impact:** HIGH - Invalid card numbers are accepted if amount > 0
**Tests Detecting It:** 7 failing tests in `test_req_payment_invalid_card_number_not_16_digits`

### 5. **Test Code Quality**
- ✅ Readable test names following naming conventions
- ✅ Good use of `setUp()` methods for test fixtures
- ✅ Proper use of assertions (`assertEqual`, `assertRaises`, `assertLess`, etc.)
- ✅ Descriptive docstrings explaining test purpose
- ✅ Use of `subTest` for parametric testing

### 6. **Requirements-Based Testing**
- ✅ Tests directly map to system requirements (Requirement #1-11)
- ✅ Each test has clear comments linking to requirements
- ✅ Validates discount stacking, cart operations, receipt generation, etc.

---

## ❌ Critical Gaps & Issues

### 1. **MISSING: Written Report (2000 words)**
**STATUS: NOT FOUND**

The coursework explicitly requires:
> "You are required to write a report that explains your approach to testing the provided software. The report should be up to 2000 words."

**What's Missing:**
- ❌ No report document found in the workspace
- ❌ No explanation of testing approach
- ❌ No discussion of types of testing implemented
- ❌ No explanation of which parts of code were prioritized for testing
- ❌ No discussion of trade-offs (time constraints, resource limitations)
- ❌ No reflection on challenges faced
- ❌ No documentation of detected faults with explanations
- ❌ No coverage report included in a report document

**Recommendation:** Create a comprehensive report covering:
1. **Introduction** - Overview of the software and testing objectives
2. **Testing Approach** - Types of testing used (unit, integration, E2E)
3. **Test Prioritization** - Which components were prioritized and why
4. **Testing Techniques** - Equivalence partitioning, boundary value testing, etc.
5. **Trade-offs** - Time/resource constraints, coverage vs. depth decisions
6. **Challenges** - Difficulties encountered (mocking, understanding requirements, etc.)
7. **Bugs Found** - Detailed documentation of all 5+ bugs discovered
8. **Coverage Analysis** - Include coverage report with interpretation
9. **Conclusion** - Lessons learned, effectiveness of approach

### 2. **Failing Tests (10 failures)**
While identifying bugs is good, having failing tests suggests:
- ❌ Tests are written correctly (exposing real bugs) BUT
- ❌ No indication that you've documented which failures are "expected" (demonstrating bugs)
- ❌ Could be interpreted as incomplete testing if not explained

**Recommendation:** Either:
- Fix the bugs in the source code, OR
- Clearly document in your report that these failures demonstrate discovered bugs

### 3. **Limited Mock Usage Documentation**
While you use mocks effectively, the report should explain:
- Why mocking was necessary
- What components were isolated
- How mocks helped test specific functionality

### 4. **No Performance or Security Testing**
Your tests focus on functional correctness, but don't address:
- ❌ Performance testing (how system handles load)
- ❌ Security testing (SQL injection, XSS if applicable)
- ❌ Concurrency testing (thread safety - though OrderService has a lock)

**Note:** This may not be required for the coursework, but worth mentioning in your report as potential future work.

### 5. **Coverage Report Not in Written Document**
- ✅ You generated HTML coverage report (`htmlcov/index.html`)
- ✅ You have 98% coverage
- ❌ No written report document incorporating this coverage data

---

## 📊 Code Coverage Analysis

### Overall: 98% Coverage

| Module | Statements | Miss | Coverage |
|--------|-----------|------|----------|
| CartItem.py | 10 | 0 | 100% |
| Customer.py | 15 | 2 | 87% |
| CustomerType.py | 5 | 0 | 100% |
| DiscountService.py | 30 | 0 | 100% |
| InventoryService.py | 7 | 0 | 100% |
| OrderService.py | 17 | 3 | 82% |
| PaymentService.py | 5 | 1 | 80% |
| Product.py | 17 | 0 | 100% |
| ShoppingCart.py | 37 | 0 | 100% |

### Areas with Lower Coverage:
1. **Customer.py (87%)** - 2 missed statements
2. **OrderService.py (82%)** - 3 missed statements (likely exception handling paths)
3. **PaymentService.py (80%)** - 1 missed statement

**Recommendation:** Investigate what code paths are missed and either:
- Add tests to cover them, OR
- Document in your report why they weren't covered (e.g., error handling for unreachable states)

---

## 🎯 Testing Prioritization Assessment

### High Priority (Well Covered)
✅ **ShoppingCart & DiscountService** - Core business logic, 100% coverage
✅ **Product & CartItem** - Fundamental data models, 100% coverage
✅ **Requirements-based E2E tests** - Validates complete workflows

### Medium Priority (Good Coverage)
✅ **Customer** - 87% coverage, main functionality tested
✅ **OrderService** - 82% coverage, critical paths tested with mocks

### Lower Priority (Acceptable)
✅ **PaymentService & InventoryService** - Simple validation logic, 80-100% coverage

### Rationale (Inferred from Your Tests)
Your prioritization shows good judgment:
1. **Business Logic First** - Discount calculations are the most complex
2. **Critical Path Testing** - Order placement and payment processing
3. **Data Validation** - Input validation for all entities
4. **Integration Points** - Service interactions with mocking

---

## 🔍 Test Quality Analysis

### Strengths:
1. **Clear Test Structure** - Well-organized test classes
2. **Good Naming** - Test names clearly describe what's being tested
3. **Assertions** - Appropriate assertions with helpful error messages
4. **Documentation** - Docstrings explain test purpose and link to requirements

### Areas for Improvement:
1. **Parametric Testing** - Could use more `@parameterized` or `subTest` for similar test cases
2. **Test Data Management** - Consider using test fixtures or factory patterns
3. **Assertion Messages** - Some assertions could have more descriptive messages
4. **Edge Case Coverage** - Could add more extreme boundary tests (e.g., extremely long names, very large numbers)

---

## 📝 Recommendations for Completion

### Priority 1: CRITICAL - Write the Report
Create a document named `Testing_Report.pdf` or `Testing_Report.docx` with:

1. **Introduction (200 words)**
   - Overview of the e-commerce shopping cart system
   - Testing objectives
   - Scope of testing

2. **Testing Approach (400 words)**
   - Unit Testing - Isolated component testing
   - Integration Testing - Service interactions with mocks
   - System/E2E Testing - Complete requirement validation
   - Justify why these approaches were chosen

3. **Testing Techniques (400 words)**
   - Equivalence Class Partitioning (with examples from your tests)
   - Boundary Value Testing (with examples)
   - Requirements-Based Testing
   - Explain rationale for technique selection

4. **Test Prioritization (300 words)**
   - Explain why you focused on ShoppingCart, DiscountService first
   - Discuss business logic complexity as driver
   - Justify lower priority areas

5. **Trade-offs & Constraints (250 words)**
   - Time constraints affecting test depth
   - Decision to mock vs. use real implementations
   - Coverage vs. quality trade-offs
   - Scope limitations (no performance testing)

6. **Challenges & Solutions (250 words)**
   - Understanding complex discount stacking logic
   - Setting up proper mocking for service dependencies
   - Designing tests that clearly expose bugs
   - How you overcame each challenge

7. **Bugs Discovered (300 words)**
   - Document all 5+ bugs found
   - For each bug:
     * Location in code
     * How it was detected (which test)
     * Impact/severity
     * Expected vs. actual behavior

8. **Coverage Analysis (200 words)**
   - Include coverage report screenshot or table
   - Discuss 98% coverage achievement
   - Explain uncovered code paths
   - Reflect on coverage goals

9. **Conclusion (100 words)**
   - Summary of testing effectiveness
   - Lessons learned
   - Reflection on testing process

### Priority 2: MEDIUM - Document Failing Tests
Add comments or a separate document explaining:
- Which test failures are intentional (demonstrating bugs)
- Which bugs you chose to leave unfixed to show discovery
- How each failure maps to a discovered fault

### Priority 3: LOW - Enhance Tests (Optional)
If time permits:
- Add more parametric tests
- Increase coverage to 100%
- Add negative test cases for edge scenarios
- Add performance benchmarks

---

## ✅ Summary Checklist

### What You Have:
- [x] Comprehensive test suite (28 tests)
- [x] Multiple testing types (unit, integration, E2E)
- [x] Testing techniques (EC, BVT, requirements-based)
- [x] Bug detection (5+ bugs identified)
- [x] High code coverage (98%)
- [x] Coverage report generated (HTML)
- [x] Use of mocks for isolation
- [x] Readable, well-structured test code

### What You Need:
- [ ] **Written report (2000 words) - CRITICAL**
- [ ] Coverage report included in written document
- [ ] Explanation of testing approach
- [ ] Documentation of trade-offs
- [ ] Discussion of challenges faced
- [ ] Detailed bug documentation with explanations
- [ ] Reflection on testing process
- [ ] Clear explanation of which test failures are demonstrating bugs

---

## Final Grade Estimation

**Current State:** 
- **Technical Implementation:** 85-90% (Excellent test code and coverage)
- **Report/Documentation:** 0% (Missing required written report)
- **Overall Estimated:** 40-50% (Major component missing)

**With Complete Report:**
- **Technical Implementation:** 85-90%
- **Report/Documentation:** 80-90% (Depending on quality)
- **Overall Estimated:** 82-90% (First class honors potential)

---

## Conclusion

Your testing implementation is **excellent** from a technical standpoint. You demonstrate:
- Strong understanding of testing principles
- Effective use of various testing techniques
- Good code quality and structure
- Successful bug detection
- High test coverage

**However**, you are missing the **critical written report component** which is likely worth 50% or more of the coursework marks. 

**Action Required:** Write the 2000-word report as soon as possible, incorporating:
- Your testing approach and rationale
- The bugs you discovered
- Your coverage analysis
- Challenges and trade-offs
- Reflection on the process

With the report complete, your coursework would be excellent quality and worthy of a first-class grade.
