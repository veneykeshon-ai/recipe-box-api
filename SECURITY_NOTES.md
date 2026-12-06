2026-12-06
- Anonymous GET /recipes returns all recipes, including ones with "is_public": false (no identity or auth required).
- Anonymous PATCH /recipes/2 successfully changes the stored recipe title (no identity or auth required).
- Anonymous POST /recipes creates a new recipe (no identity or auth required).
- Anonymous DELETE /recipes/4 successfully deletes an existing recipe (no identity or auth required).