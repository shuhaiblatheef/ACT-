# ACT website

Website for **Advanced Crescent Trading FZC LLC** (ACT), a general trading and petrochemical trading company in Sohar Free Zone, Oman.

- Domain: https://www.actgulf.com
- Email: info@actgulf.com · Phone: +968 9248 5155

## Pages

| File | Page |
|---|---|
| `index.html` | Home: opening animation, hero, products, industries, services, values, process, FAQ, contact |
| `about.html` | About ACT |
| `contact.html` | Contact, enquiry form, regional reach map |
| `service-storage.html` | Storage solutions |
| `service-drumming.html` | Drumming & packing |
| `service-blending.html` | Blending & tolling |
| `service-delivery.html` | Just-in-time delivery |
| `service-account.html` | Account management |

## Structure

- `css/site.css`, `css/pages.css`: shared and inner-page styles
- `js/common.js`: menu, services dropdown, page transitions
- `js/inner.js`: inner-page animations and enquiry forms
- `img/`: photos, share image and icons
- `sitemap.xml`, `robots.txt`, `favicon.svg`, `favicon-32.png`

## Hosting

Plain static site with no build step. Upload all files to the web root of actgulf.com.
After launch, submit `https://www.actgulf.com/sitemap.xml` in Google Search Console.

Enquiry forms open the visitor's email app addressed to info@actgulf.com.
