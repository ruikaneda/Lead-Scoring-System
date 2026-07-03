# 🎯 Business Problem

## Background

**X Education** sells online courses to working professionals. Every day, many
people visit the website, watch videos, or fill out a form — becoming "leads."
The sales team then calls these leads to try to convert them into paying
customers.

The problem: there are **far more leads than the sales team can call**. Right
now, the team contacts leads in roughly the order they arrive, which means they
spend a lot of time on people who were never likely to buy — and sometimes miss
the people who were.

Historically, only about **30% of leads convert** into customers. Management
wants to raise that conversion rate without hiring more salespeople.

## The Core Question

> **"Out of all our leads, which ones should the sales team call *first* to
> convert the most customers with the least wasted effort?"**

## The Idea: A Lead Score

Instead of treating every lead the same, we build a model that gives each lead a
**score from 0 to 100** based on how likely they are to convert. The sales team
then calls the **highest-scoring leads first**.

- **High score (70–100):** hot lead — call immediately
- **Medium score (40–69):** nurture — follow up with email/lower effort
- **Low score (0–39):** cold — deprioritize

## Analytical Questions This Project Answers

1. **Prediction** — Can we accurately predict which leads will convert?
2. **Prioritization** — Which leads deserve the sales team's time first?
3. **Drivers** — What behaviors and traits make a lead more likely to convert?
   (e.g., time spent on the website, lead source, occupation)
4. **Business impact** — How much better is calling model-ranked leads than
   calling leads at random?

## Who Would Use This

- **Sales reps** — a daily ranked call list
- **Sales managers** — to allocate the team's time efficiently
- **Marketing** — to learn which lead sources and behaviors produce buyers

## Success Criteria

- A model that reliably separates likely converters from unlikely ones
  (measured by ROC-AUC and precision)
- A clear, ranked lead list the sales team can use immediately
- Evidence that prioritizing by score beats calling leads at random

---

> 📝 **Note:** This is a realistic business framing built around a well-known
> public dataset used for lead-scoring case studies.
