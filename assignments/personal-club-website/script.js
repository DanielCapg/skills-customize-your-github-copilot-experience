const filterButtons = document.querySelectorAll("[data-filter]");
const eventCards = document.querySelectorAll(".event-card");

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const selectedCategory = button.dataset.filter;

    filterButtons.forEach((filterButton) => {
      filterButton.setAttribute(
        "aria-pressed",
        String(filterButton === button),
      );
    });

    eventCards.forEach((card) => {
      const shouldShow =
        selectedCategory === "all" ||
        card.dataset.category === selectedCategory;
      card.hidden = !shouldShow;
    });
  });
});
