# Team Meeting Notes

**Date:** March 30, 2026  
**Time:** 9:30 - 11:30
**Location:** Remote (discord) 

**Attendees:**  
- Su Noble Aung  
- Lorenz Hunter  
- Rokin Prottoy  
- Kevin Chacko  

---

## Agenda
- Resolve failing tests in Flask application  
- Debug database schema and template mismatches  
- Fix GitHub Actions failures  
- Address merge conflicts and refactoring issues  

---

## Discussion Summary

During this session, significant time was spent debugging issues that arose after merging changes from the main branch. Although the application was previously functioning correctly, merging introduced multiple inconsistencies across the database schema, templates, and application routes.

The team identified that the primary issue stemmed from mismatched column names in the database schema. The application logic and tests expected a column named `words`, while parts of the codebase still referenced `text`. This inconsistency caused insertion and rendering failures. The schema was corrected to ensure alignment with the application and tests.

Template-related bugs were discovered. The HTML template was incorrectly referencing `entry.text` instead of `entry.words`, which prevented stored content from displaying. This was corrected, and rendering behavior was verified. Minor formatting mismatches in test expectations, such as incorrect spacing in escaped HTML (`&lt;Hello&gt;`), were also fixed.

A major portion of the work involved resolving issues introduced during the merge process. Some previously fixed code had been unintentionally overwritten or reverted, leading to repeated debugging of the same problems. There were also complications with route logic, where the `/main` route incorrectly depended on form data that was not available after redirects, causing runtime errors. This required refactoring to safely handle both POST and GET requests.

The team also addressed GitHub Actions failures. The tests were not being detected initially due to improper naming conventions, which was resolved by renaming the test file to follow pytest standards. Further failures were tied to the issues above and were resolved incrementally.

The debugging and refactoring process was more time-consuming than expected due to merge conflicts, inconsistent code states, and dependencies between different parts of the application. Despite these challenges, the team systematically identified and resolved each issue, restoring functionality and test reliability.

---

## Outcome
- Fixed schema mismatch (`text` → `words`)  
- Corrected template rendering (`entry.words`)  
- Fixed test expectation formatting  
- Resolved pytest discovery issue  
- Refactored `/main` route to handle redirects safely  
- Addressed merge conflicts and restored broken functionality  

---

## Next Steps
- Ensure consistency before future merges  
- Test thoroughly after merging branches  
- Maintain clear naming conventions across schema, routes, and templates  
- Continue development on remaining project features  