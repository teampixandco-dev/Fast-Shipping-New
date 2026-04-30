import os

files_to_update = [
    "about.html", "blog.html", "blog-single.html", "booking.html", 
    "certifications.html", "contact.html", "faq.html", "gallery.html", 
    "index.html", "service-air.html", "service-Customs Brokerage.html", 
    "service-sea.html", "service-ship spare.html", "service-single.html", 
    "service-trucking.html", "services-2.html", "team.html", "track-result.html"
]

search_footer = """                            <div class="op-5 fs-15">Email</div>
                            <h3>contact@logixpress.com</h3>

                            <div class="spacer-20"></div>

                            <div class="op-5 fs-15">Phone</div>
                            <h3>+929 333 9296</h3>

                            <div class="spacer-20"></div>

                            <div class="op-5 fs-15">Office Location</div>
                            <h3>100 S Main St, New York, NY</h3>"""

replace_footer = """                            <div class="op-5 fs-15">Email</div>
                            <h3>sujith@fastinternationalsshipping.com</h3>

                            <div class="spacer-20"></div>

                            <div class="op-5 fs-15">Phone</div>
                            <h3>+94-112-243727</h3>
                            <h3>+94-777-938998</h3>

                            <div class="spacer-20"></div>

                            <div class="op-5 fs-15">Office Location</div>
                            <h3>142/1 Dandugama, Ja-ela Sri Lanka.</h3>"""

search_overlay = """            <h5>Contact Us</h5>
            <div><i class="icofont-phone me-2 op-5"></i>+929 333 9296</div>
            <div><i class="icofont-location-pin me-2 op-5"></i>100 S Main St, New York, NY </div>
            <div><i class="icofont-envelope me-2 op-5"></i>contact@logixpress.com</div>"""

replace_overlay = """            <h5>Contact Us</h5>
            <div><i class="icofont-phone me-2 op-5"></i>+94-112-243727</div>
            <div><i class="icofont-phone me-2 op-5"></i>+94-777-938998</div>
            <div><i class="icofont-location-pin me-2 op-5"></i>142/1 Dandugama, Ja-ela Sri Lanka. </div>
            <div><i class="icofont-envelope me-2 op-5"></i>sujith@fastinternationalsshipping.com</div>"""

base_path = "/home/janith/Projects/LogiXpress HTML/"

for file_name in files_to_update:
    file_path = os.path.join(base_path, file_name)
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            content = f.read()
        
        new_content = content.replace(search_footer, replace_footer)
        new_content = new_content.replace(search_overlay, replace_overlay)
        
        if new_content != content:
            with open(file_path, 'w') as f:
                f.write(new_content)
            print(f"Updated {file_name}")
        else:
            print(f"No changes for {file_name} (might have different indentation or already updated)")
