/**
 * StudentHub Portal - FAQ Accordion Interactivity (Practical 4)
 * - Collapsible FAQ Accordion with smooth transitions
 * - Real-time FAQ Search Filter
 * - Keyboard Accessibility
 */

document.addEventListener('DOMContentLoaded', () => {
    const faqItems = document.querySelectorAll('.faq-item');
    const faqSearchInput = document.getElementById('faqSearchInput');

    // 1. Accordion Toggle Logic
    faqItems.forEach(item => {
        const header = item.querySelector('.faq-header');
        if (header) {
            header.addEventListener('click', () => {
                const isActive = item.classList.contains('active');

                // Close all other FAQ items for a clean single-open accordion feel
                faqItems.forEach(otherItem => {
                    if (otherItem !== item) {
                        otherItem.classList.remove('active');
                        const otherHeader = otherItem.querySelector('.faq-header');
                        if (otherHeader) otherHeader.setAttribute('aria-expanded', 'false');
                    }
                });

                // Toggle current item
                item.classList.toggle('active', !isActive);
                header.setAttribute('aria-expanded', String(!isActive));
            });
        }
    });

    // 2. Real-time Search Filter for FAQs
    if (faqSearchInput) {
        faqSearchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();

            faqItems.forEach(item => {
                const questionText = item.querySelector('.faq-header')?.textContent.toLowerCase() || '';
                const answerText = item.querySelector('.faq-body')?.textContent.toLowerCase() || '';

                if (questionText.includes(query) || answerText.includes(query)) {
                    item.style.display = 'block';
                } else {
                    item.style.display = 'none';
                }
            });
        });
    }
});
