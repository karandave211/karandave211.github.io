---
layout: knowledge
title: SEO and research
description: Practical approaches to technical SEO, content, search analytics and market research by Karan Dave.
permalink: /
---
<div class="hero">
  <div>
    <h1>Practical notes on search and research</h1>
    <p class="intro">Guides, audits and market research by Karan Dave, SEO Analyst at SHALIGRAM.</p>
    <a class="button" href="#insights">Browse the guides</a>
  </div>
  <aside class="feature review-panel" aria-labelledby="review-title">
    <p class="eyebrow">On-page SEO</p>
    <h2 id="review-title">Review a page in three steps</h2>
    <details name="on-page-review" open>
      <summary>Search intent</summary>
      <p>What does the reader need to do? A checklist page should help them carry out the review directly.</p>
    </details>
    <details name="on-page-review">
      <summary>Page structure</summary>
      <p>Place the main answer early and make each step easy to find under a descriptive heading.</p>
    </details>
    <details name="on-page-review">
      <summary>Internal links</summary>
      <p>Link to an audit example where it will help readers apply the checklist.</p>
    </details>
    <a href="{{ '/seo-playbook/' | relative_url }}">Open the on-page playbook ↗</a>
  </aside>
</div>

<section id="solutions">
  <h2>Start with a problem</h2>
  <p class="section-intro">Choose what you’re trying to improve to see the approach and what it can produce.</p>
  <div class="rows">
    {% for item in site.data.knowledge %}
    <a href="{{ item.slug | prepend: '/' | append: '/#approach' | relative_url }}">
      <span>{{ item.problem }}<small>{{ item.name }}</small></span><span aria-hidden="true">↗</span>
    </a>
    {% endfor %}
  </div>
</section>

<section id="services">
  <h2>Services</h2>
  <p class="section-intro">Explore what each area covers, what a review produces and an example you can read.</p>
  <div class="grid">
    {% for item in site.data.knowledge %}
    <article class="card">
      <h3><a href="{{ item.slug | prepend: '/' | append: '/' | relative_url }}">{{ item.name }}</a></h3>
      <p>{{ item.summary }}</p>
      <p class="card-detail">{{ item.deliverable }}</p>
    </article>
    {% endfor %}
  </div>
</section>

<section id="selected-work">
  <h2>Selected work</h2>
  {% include research-cards.html %}
  <p class="section-link"><a href="{{ '/projects/' | relative_url }}">Explore all projects ↗</a></p>
</section>

<section id="insights">
  <h2>Published outcomes and resources</h2>
  <div class="grid">
    <article class="card">
      <p class="eyebrow">Published guide</p>
      <h3>Contact page SEO and UX</h3>
      <p>Review how a contact page helps visitors find the information they need and get in touch.</p>
      <a href="{{ '/seo/user%20experience/optimise-contact-page-seo-ux/' | relative_url }}">Read the contact page guide</a>
    </article>
    {% for item in site.data.knowledge %}
    <article class="card">
      <p class="eyebrow">{{ item.label }}</p>
      <h3>{{ item.result }}</h3>
      <p>{{ item.evidence }}</p>
      <a href="{{ item.link | relative_url }}">{{ item.action }}</a>
    </article>
    {% endfor %}
  </div>
</section>
