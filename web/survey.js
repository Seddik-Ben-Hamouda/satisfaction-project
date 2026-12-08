function makeTableRow(values) {
  const row = document.createElement("tr");
  values.forEach((value) => {
    const cell = document.createElement("td");
    cell.textContent = value;
    row.append(cell);
  });
  return row;
}

function renderFactorResults(data) {
  const tableBody = document.querySelector("#factor-table-body");
  const highlights = document.querySelector("#factor-highlights");
  const rankedFactors = [...data.service_factors].sort(
    (first, second) => second.mean - first.mean,
  );

  rankedFactors.forEach((factor) => {
    tableBody.append(
      makeTableRow([factor.name, factor.mean.toFixed(2), factor.responses]),
    );
  });

  const highest = rankedFactors[0];
  const lowest = rankedFactors[rankedFactors.length - 1];
  [
    {
      label: "Highest average rating",
      name: highest.name,
      value: `${highest.mean.toFixed(2)} / 5`,
    },
    {
      label: "Lowest average rating",
      name: lowest.name,
      value: `${lowest.mean.toFixed(2)} / 5`,
    },
    {
      label: "Responses for the lowest-rated area",
      name: lowest.name,
      value: `${lowest.responses} responses`,
    },
  ].forEach((item) => {
    const card = document.createElement("article");
    card.className = "insight-card";
    const label = document.createElement("span");
    label.className = "insight-label";
    label.textContent = item.label;
    const value = document.createElement("strong");
    value.textContent = item.value;
    const name = document.createElement("span");
    name.textContent = item.name;
    card.append(label, value, name);
    highlights.append(card);
  });
}

function renderGroupResults(groupComparisons) {
  const container = document.querySelector("#group-tables");
  Object.entries(groupComparisons).forEach(([title, groups]) => {
    const card = document.createElement("section");
    card.className = "table-card";
    const heading = document.createElement("h3");
    heading.textContent = title;
    const scroll = document.createElement("div");
    scroll.className = "table-scroll";
    const table = document.createElement("table");
    table.innerHTML =
      "<thead><tr><th scope=\"col\">Group</th><th scope=\"col\">Average satisfaction / 5</th><th scope=\"col\">Responses</th></tr></thead>";
    const body = document.createElement("tbody");
    groups.forEach((group) => {
      body.append(
        makeTableRow([
          group.name,
          group.mean_satisfaction.toFixed(2),
          group.responses,
        ]),
      );
    });
    table.append(body);
    scroll.append(table);
    card.append(heading, scroll);
    container.append(card);
  });
}

function renderIntentions(containerSelector, results) {
  const container = document.querySelector(containerSelector);
  Object.entries(results).forEach(([answer, count]) => {
    const row = document.createElement("div");
    row.className = "intent-row";
    const label = document.createElement("span");
    label.textContent = answer.charAt(0).toUpperCase() + answer.slice(1);
    const value = document.createElement("strong");
    value.textContent = count;
    row.append(label, value);
    container.append(row);
  });
}

async function loadSurveySummary() {
  const response = await fetch("data/survey_summary.json");
  if (!response.ok) {
    throw new Error(`Could not load survey summary (HTTP ${response.status}).`);
  }
  const data = await response.json();

  document.querySelector('[data-stat="responses"]').textContent = data.responses;
  document.querySelector('[data-stat="mean-satisfaction"]').textContent =
    data.overall_satisfaction.mean.toFixed(2);
  document.querySelector('[data-stat="mean-satisfaction-copy"]').textContent =
    data.overall_satisfaction.mean.toFixed(2);
  document.querySelector('[data-stat="high-satisfaction"]').textContent =
    data.overall_satisfaction.high_satisfaction;
  document.querySelector('[data-stat="lower-satisfaction"]').textContent =
    data.overall_satisfaction.lower_satisfaction;

  renderFactorResults(data);
  renderGroupResults(data.group_comparisons);
  data.spearman_associations.forEach((association) => {
    document
      .querySelector("#association-table-body")
      .append(
        makeTableRow([
          association.name,
          association.rho.toFixed(2),
          association.responses,
        ]),
      );
  });
  renderIntentions("#recommendation-results", data.recommendation);
  renderIntentions("#continue-results", data.continue_using);
  document.querySelector("#survey-status").textContent =
    `Summary loaded from ${data.source}.`;
}

loadSurveySummary().catch((error) => {
  const errorMessage = document.querySelector("#survey-error");
  errorMessage.textContent =
    `${error.message} Start the local web server using the README instructions, then reload this page.`;
  errorMessage.hidden = false;
  document.querySelector("#survey-status").textContent =
    "The survey summary could not be loaded.";
});
