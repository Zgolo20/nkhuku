import streamlit as st
from datetime import datetime
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Premium Poultry Farm - Quality Chickens & Eggs",
    page_icon="🐔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern, responsive design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 60px 20px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .hero-title {
        font-size: 3em;
        font-weight: 700;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .hero-subtitle {
        font-size: 1.3em;
        font-weight: 300;
        margin-bottom: 30px;
    }
    
    /* Feature Cards */
    .feature-card {
        background: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
        border-left: 5px solid #667eea;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    .feature-icon {
        font-size: 3em;
        margin-bottom: 15px;
    }
    
    .feature-title {
        font-size: 1.5em;
        font-weight: 600;
        color: #333;
        margin-bottom: 10px;
    }
    
    .feature-description {
        color: #666;
        line-height: 1.6;
    }
    
    /* Product Cards */
    .product-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    
    .product-card:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    
    .product-name {
        font-size: 1.8em;
        font-weight: 600;
        color: #333;
        margin: 15px 0;
    }
    
    .product-price {
        font-size: 2em;
        font-weight: 700;
        color: #667eea;
        margin: 10px 0;
    }
    
    .product-description {
        color: #555;
        margin: 10px 0;
        line-height: 1.5;
    }
    
    /* Stats Section */
    .stat-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin: 10px 0;
    }
    
    .stat-number {
        font-size: 3em;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 1.1em;
        font-weight: 300;
    }
    
    /* Contact Form */
    .contact-form {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 15px 30px;
        border-radius: 10px;
        border: none;
        font-size: 1.1em;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* Testimonial Card */
    .testimonial {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        margin: 15px 0;
        border-left: 4px solid #667eea;
    }
    
    .testimonial-text {
        font-style: italic;
        color: #555;
        margin-bottom: 15px;
        line-height: 1.6;
    }
    
    .testimonial-author {
        font-weight: 600;
        color: #333;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2em;
        }
        .hero-subtitle {
            font-size: 1em;
        }
        .product-name {
            font-size: 1.3em;
        }
        .product-price {
            font-size: 1.5em;
        }
        .stat-number {
            font-size: 2em;
        }
    }
    
    /* Section Headers */
    .section-header {
        font-size: 2.5em;
        font-weight: 700;
        text-align: center;
        margin: 40px 0 30px 0;
        color: #333;
    }
    
    .section-subheader {
        text-align: center;
        color: #666;
        font-size: 1.2em;
        margin-bottom: 40px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.image("https://via.placeholder.com/250x100/667eea/ffffff?text=Poultry+Farm", use_container_width=True)
    st.markdown("### 🧭 Navigation")
    page = st.radio("Go to:", ["🏠 Home", "🐔 Products", "💰 Pricing", "📞 Contact", "ℹ️ About Us"])
    
    st.markdown("---")
    st.markdown("### 📍 Quick Info")
    st.info("**Location:** Lilongwe, Malawi\n\n**Hours:** Mon-Sat, 7AM-6PM\n\n**Phone:** +265 999 123 456")
    
    st.markdown("---")
    st.markdown("### 🌟 Special Offer")
    st.success("**10% OFF** on orders above MK 50,000!")

# HOME PAGE
if page == "🏠 Home":
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">🐔 Premium Poultry Farm</h1>
        <p class="hero-subtitle">Quality Chickens, Fresh Eggs & Expert Poultry Solutions</p>
        <p style="font-size: 1.1em;">Proudly serving Malawi with the finest poultry products since 2015</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats Section
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">5000+</div>
            <div class="stat-label">Birds in Stock</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">1000+</div>
            <div class="stat-label">Happy Customers</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">8+</div>
            <div class="stat-label">Years Experience</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">100%</div>
            <div class="stat-label">Organic Feed</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='section-header'>Why Choose Us?</h2>", unsafe_allow_html=True)
    
    # Features Section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌾</div>
            <h3 class="feature-title">Organic Feed</h3>
            <p class="feature-description">All our chickens are fed with 100% organic, locally-sourced grain and supplements for optimal health and taste.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🏥</div>
            <h3 class="feature-title">Veterinary Care</h3>
            <p class="feature-description">Regular health checks and vaccinations by certified veterinarians ensure disease-free, healthy birds.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🚚</div>
            <h3 class="feature-title">Free Delivery</h3>
            <p class="feature-description">Free delivery within Lilongwe for orders above MK 30,000. Extended delivery to all major cities in Malawi.</p>
        </div>
        """, unsafe_allow_html=True)
    
    col4, col5, col6 = st.columns(3)
    
    with col4:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">💯</div>
            <h3 class="feature-title">Quality Guarantee</h3>
            <p class="feature-description">30-day quality guarantee on all our products. Your satisfaction is our priority.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎓</div>
            <h3 class="feature-title">Expert Advice</h3>
            <p class="feature-description">Free consultation and farming tips from our experienced poultry specialists.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col6:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">💳</div>
            <h3 class="feature-title">Flexible Payment</h3>
            <p class="feature-description">Accept cash, mobile money (Airtel Money, TNM Mpamba), and bank transfers.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Testimonials
    st.markdown("<h2 class='section-header'>What Our Customers Say</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="testimonial">
            <p class="testimonial-text">"Best poultry farm in Malawi! The chickens are healthy and the eggs are always fresh. Delivery is prompt and professional. Highly recommended!"</p>
            <p class="testimonial-author">- John Phiri, Restaurant Owner</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="testimonial">
            <p class="testimonial-text">"I've been buying from Premium Poultry Farm for 3 years now. Their expert advice helped me start my own small poultry business. Excellent service!"</p>
            <p class="testimonial-author">- Grace Banda, Small-scale Farmer</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="testimonial">
            <p class="testimonial-text">"The quality of broilers is outstanding! Perfect size, healthy, and delicious. The prices are fair and competitive. Will continue buying from them."</p>
            <p class="testimonial-author">- Peter Mwale, Butchery Owner</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="testimonial">
            <p class="testimonial-text">"Reliable supplier for our hotel. Fresh eggs delivered every week without fail. Professional team and great customer service!"</p>
            <p class="testimonial-author">- Sarah Chirwa, Hotel Manager</p>
        </div>
        """, unsafe_allow_html=True)

# PRODUCTS PAGE
elif page == "🐔 Products":
    st.markdown("<h1 class='section-header'>Our Products</h1>", unsafe_allow_html=True)
    st.markdown("<p class='section-subheader'>Premium quality poultry products for every need</p>", unsafe_allow_html=True)
    
    # Live Chickens Section
    st.markdown("### 🐔 Live Chickens")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🐓</div>
            <h3 class="product-name">Broilers</h3>
            <p class="product-description">6-8 weeks old, 2-2.5 kg average weight. Perfect for meat production.</p>
            <p class="product-price">MK 8,500</p>
            <p style="color: #555; font-weight: 600;">per bird</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🐔</div>
            <h3 class="product-name">Layers (POL)</h3>
            <p class="product-description">18-20 weeks old, ready to lay. High egg production rate.</p>
            <p class="product-price">MK 12,000</p>
            <p style="color: #555; font-weight: 600;">per bird</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🐥</div>
            <h3 class="product-name">Day-Old Chicks</h3>
            <p class="product-description">Vaccinated, healthy chicks. Both broilers and layers available.</p>
            <p class="product-price">MK 1,200</p>
            <p style="color: #555; font-weight: 600;">per chick</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Eggs Section
    st.markdown("### 🥚 Fresh Eggs")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🥚</div>
            <h3 class="product-name">Tray (30 eggs)</h3>
            <p class="product-description">Fresh, large-sized eggs from free-range chickens.</p>
            <p class="product-price">MK 6,500</p>
            <p style="color: #555; font-weight: 600;">per tray</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">📦</div>
            <h3 class="product-name">Crate (360 eggs)</h3>
            <p class="product-description">Wholesale pack. Best for restaurants and retailers.</p>
            <p class="product-price">MK 72,000</p>
            <p style="color: #555; font-weight: 600;">per crate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🥚</div>
            <h3 class="product-name">Fertilized Eggs</h3>
            <p class="product-description">For hatching. High hatch rate guaranteed.</p>
            <p class="product-price">MK 500</p>
            <p style="color: #555; font-weight: 600;">per egg</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Special Products
    st.markdown("### ⭐ Special Products")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🦃</div>
            <h3 class="product-name">Free-Range Chickens</h3>
            <p class="product-description">Organic, naturally raised chickens. Superior taste and quality.</p>
            <p class="product-price">MK 15,000</p>
            <p style="color: #555; font-weight: 600;">per bird (3-4 kg)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="product-card">
            <div style="font-size: 4em;">🐓</div>
            <h3 class="product-name">Roosters</h3>
            <p class="product-description">Healthy breeding roosters for your farm.</p>
            <p class="product-price">MK 10,000</p>
            <p style="color: #555; font-weight: 600;">per rooster</p>
        </div>
        """, unsafe_allow_html=True)

# PRICING PAGE
elif page == "💰 Pricing":
    st.markdown("<h1 class='section-header'>Pricing & Packages</h1>", unsafe_allow_html=True)
    st.markdown("<p class='section-subheader'>Competitive prices with volume discounts</p>", unsafe_allow_html=True)
    
    # Pricing Table
    st.markdown("### 📊 Complete Price List")
    
    pricing_data = {
        "Product": [
            "Broilers (2-2.5 kg)",
            "Layers - POL (18-20 weeks)",
            "Day-Old Chicks - Broiler",
            "Day-Old Chicks - Layer",
            "Eggs - Tray (30 pcs)",
            "Eggs - Crate (360 pcs)",
            "Fertilized Eggs",
            "Free-Range Chicken (3-4 kg)",
            "Roosters",
            "Spent Layers"
        ],
        "Unit Price (MK)": [
            "8,500",
            "12,000",
            "1,200",
            "1,200",
            "6,500",
            "72,000",
            "500",
            "15,000",
            "10,000",
            "5,500"
        ],
        "Bulk Price (100+)": [
            "8,000",
            "11,500",
            "1,100",
            "1,100",
            "6,200",
            "70,000",
            "450",
            "14,500",
            "9,500",
            "5,000"
        ],
        "Minimum Order": [
            "1 bird",
            "10 birds",
            "50 chicks",
            "50 chicks",
            "1 tray",
            "1 crate",
            "30 eggs",
            "1 bird",
            "1 bird",
            "10 birds"
        ]
    }
    
    df = pd.DataFrame(pricing_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Package Deals
    st.markdown("### 🎁 Special Package Deals")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">🌟 Starter Package</h3>
            <p class="product-price">MK 95,000</p>
            <p class="feature-description">
                • 100 Day-old chicks<br>
                • 2 bags of starter feed (50kg each)<br>
                • 1 feeder & 1 drinker<br>
                • Free consultation & setup guide<br>
                <br>
                <strong>Save MK 15,000!</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">🥚 Egg Production Package</h3>
            <p class="product-price">MK 550,000</p>
            <p class="feature-description">
                • 50 Point-of-Lay chickens<br>
                • 3 bags of layers mash (50kg each)<br>
                • 3 feeders & 3 drinkers<br>
                • 10 laying nests<br>
                • Free delivery within Lilongwe<br>
                <br>
                <strong>Save MK 70,000!</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">🐔 Broiler Package</h3>
            <p class="product-price">MK 180,000</p>
            <p class="feature-description">
                • 50 Broiler chickens (ready for market)<br>
                • Free delivery<br>
                • Quality certificate<br>
                • Ideal for butcheries & restaurants<br>
                <br>
                <strong>Save MK 25,000!</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">💼 Commercial Package</h3>
            <p class="product-price">MK 1,200,000</p>
            <p class="feature-description">
                • 500 Day-old chicks<br>
                • 15 bags of feed<br>
                • Complete feeding equipment<br>
                • 3-month support & consultation<br>
                • Free delivery nationwide<br>
                <br>
                <strong>Save MK 150,000!</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Calculator
    st.markdown("### 🧮 Price Calculator")
    
    calc_col1, calc_col2 = st.columns(2)
    
    with calc_col1:
        product_type = st.selectbox(
            "Select Product",
            ["Broilers", "Layers (POL)", "Day-Old Chicks", "Eggs (Tray)", "Eggs (Crate)", "Free-Range Chicken"]
        )
        
        quantity = st.number_input("Quantity", min_value=1, value=1, step=1)
    
    with calc_col2:
        prices = {
            "Broilers": 8500,
            "Layers (POL)": 12000,
            "Day-Old Chicks": 1200,
            "Eggs (Tray)": 6500,
            "Eggs (Crate)": 72000,
            "Free-Range Chicken": 15000
        }
        
        base_price = prices[product_type]
        total = base_price * quantity
        
        # Apply discount for bulk orders
        discount = 0
        if quantity >= 100:
            discount = 0.05
        elif quantity >= 50:
            discount = 0.03
        
        discount_amount = total * discount
        final_price = total - discount_amount
        
        st.markdown(f"""
        <div class="stat-box">
            <div style="font-size: 1.2em; margin-bottom: 10px;">Unit Price: MK {base_price:,.0f}</div>
            <div style="font-size: 1.2em; margin-bottom: 10px;">Subtotal: MK {total:,.0f}</div>
            <div style="font-size: 1.2em; margin-bottom: 10px;">Discount ({discount*100:.0f}%): MK {discount_amount:,.0f}</div>
            <div style="font-size: 2em; font-weight: 700; margin-top: 15px;">Total: MK {final_price:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.info("💡 **Note:** Prices are subject to change. Bulk discounts apply for orders of 50+ units. Free delivery within Lilongwe for orders above MK 30,000.")

# CONTACT PAGE
elif page == "📞 Contact":
    st.markdown("<h1 class='section-header'>Contact Us</h1>", unsafe_allow_html=True)
    st.markdown("<p class='section-subheader'>We'd love to hear from you!</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="contact-form">', unsafe_allow_html=True)
        st.markdown("### 📧 Send us a message")
        
        with st.form("contact_form"):
            name = st.text_input("Your Name *")
            email = st.text_input("Email Address *")
            phone = st.text_input("Phone Number *")
            subject = st.selectbox(
                "Subject *",
                ["General Inquiry", "Order Inquiry", "Partnership Opportunity", "Complaint", "Feedback", "Other"]
            )
            message = st.text_area("Message *", height=150)
            
            submit = st.form_submit_button("Send Message 📨")
            
            if submit:
                if name and email and phone and message:
                    st.success("✅ Thank you for your message! We'll get back to you within 24 hours.")
                else:
                    st.error("❌ Please fill in all required fields.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">📍 Visit Us</h3>
            <p class="feature-description">
                <strong>Address:</strong><br>
                Area 47, Plot 123<br>
                Lilongwe, Malawi<br><br>
                
                <strong>Phone:</strong><br>
                +265 999 123 456<br>
                +265 888 654 321<br><br>
                
                <strong>Email:</strong><br>
                info@premiumpoultry.mw<br>
                sales@premiumpoultry.mw<br><br>
                
                <strong>Business Hours:</strong><br>
                Mon - Sat: 7:00 AM - 6:00 PM<br>
                Sunday: Closed
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card" style="margin-top: 20px;">
            <h3 class="feature-title">💬 WhatsApp</h3>
            <p class="feature-description">
                Chat with us on WhatsApp for quick responses!<br><br>
                <strong>+265 999 123 456</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card" style="margin-top: 20px;">
            <h3 class="feature-title">🌐 Social Media</h3>
            <p class="feature-description">
                Follow us on:<br>
                📘 Facebook: @PremiumPoultryMW<br>
                📸 Instagram: @premiumpoultry<br>
                🐦 Twitter: @PremiumPoultryMW
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # FAQ Section
    st.markdown("### ❓ Frequently Asked Questions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("🚚 Do you offer delivery?"):
            st.write("Yes! We offer free delivery within Lilongwe for orders above MK 30,000. We also deliver to other major cities in Malawi at a small fee.")
        
        with st.expander("💳 What payment methods do you accept?"):
            st.write("We accept cash, mobile money (Airtel Money & TNM Mpamba), and bank transfers to our Standard Bank or National Bank accounts.")
        
        with st.expander("📦 What is your minimum order?"):
            st.write("Minimum order varies by product. For day-old chicks, it's 50 chicks. For eggs, it's 1 tray. For live birds, you can order as few as 1 bird.")
    
    with col2:
        with st.expander("🔄 Can I return products?"):
            st.write("We have a 30-day quality guarantee. If you're not satisfied with our products, contact us within 30 days for a replacement or refund.")
        
        with st.expander("🎓 Do you offer farming advice?"):
            st.write("Yes! We provide free consultation and farming tips to all our customers. We can help with housing, feeding, disease management, and more.")
        
        with st.expander("📅 How do I place a bulk order?"):
            st.write("For bulk orders (100+ units), please contact us directly via phone or WhatsApp. We offer special pricing and can arrange custom delivery schedules.")

# ABOUT PAGE
else:
    st.markdown("<h1 class='section-header'>About Us</h1>", unsafe_allow_html=True)
    st.markdown("<p class='section-subheader'>Your trusted partner in poultry farming</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h2 class="feature-title">Our Story</h2>
            <p class="feature-description">
                Founded in 2015, Premium Poultry Farm started as a small family business with just 200 chickens. 
                Through dedication, quality focus, and customer satisfaction, we've grown into one of Malawi's 
                leading poultry suppliers with over 5,000 birds in stock.
                <br><br>
                Our mission is to provide high-quality, affordable poultry products while promoting sustainable 
                farming practices. We believe in organic feeding, humane treatment of animals, and supporting 
                local farmers and communities.
                <br><br>
                Today, we serve restaurants, hotels, retailers, and individual customers across Malawi, 
                maintaining our commitment to quality and excellent customer service.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h2 class="feature-title">Our Values</h2>
            <p class="feature-description">
                <strong>🌾 Quality First:</strong> We never compromise on the quality of our products or services.<br><br>
                <strong>💚 Sustainability:</strong> We practice eco-friendly farming methods and use organic feed.<br><br>
                <strong>🤝 Integrity:</strong> Honest business practices and transparent pricing.<br><br>
                <strong>👥 Customer Focus:</strong> Your satisfaction and success is our priority.<br><br>
                <strong>📚 Education:</strong> We empower customers with knowledge and support.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">2015</div>
            <div class="stat-label">Established</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-box" style="margin-top: 20px;">
            <div class="stat-number">5000+</div>
            <div class="stat-label">Birds in Stock</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-box" style="margin-top: 20px;">
            <div class="stat-number">1000+</div>
            <div class="stat-label">Happy Customers</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-box" style="margin-top: 20px;">
            <div class="stat-number">100%</div>
            <div class="stat-label">Satisfaction Rate</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Team Section
    st.markdown("### 👥 Our Team")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 4em;">👨‍💼</div>
            <h3 class="feature-title">James Chirwa</h3>
            <p style="color: #667eea; font-weight: 600;">Founder & CEO</p>
            <p class="feature-description">15 years of experience in poultry farming and agribusiness management.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 4em;">👩‍⚕️</div>
            <h3 class="feature-title">Dr. Mary Banda</h3>
            <p style="color: #667eea; font-weight: 600;">Veterinary Officer</p>
            <p class="feature-description">Certified veterinarian ensuring the health and welfare of all our birds.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 4em;">👨‍🌾</div>
            <h3 class="feature-title">Peter Mwale</h3>
            <p style="color: #667eea; font-weight: 600;">Farm Manager</p>
            <p class="feature-description">Expert in poultry nutrition and biosecurity management.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Certifications
    st.markdown("### 🏆 Certifications & Memberships")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">✅ Certified & Verified</h3>
            <p class="feature-description">
                • Ministry of Agriculture Licensed<br>
                • Malawi Bureau of Standards Certified<br>
                • Veterinary Department Approved<br>
                • ISO 9001:2015 Quality Management<br>
                • Organic Farming Certified
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3 class="feature-title">🤝 Professional Memberships</h3>
            <p class="feature-description">
                • Malawi Poultry Association<br>
                • Farmers Union of Malawi<br>
                • Lilongwe Chamber of Commerce<br>
                • National Smallholder Farmers Association<br>
                • African Poultry Network
            </p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; padding: 30px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white; margin-top: 40px;">
    <h3 style="margin-bottom: 15px;">🐔 Premium Poultry Farm</h3>
    <p style="margin: 5px 0;">Quality Chickens, Fresh Eggs & Expert Poultry Solutions</p>
    <p style="margin: 5px 0;">📍 Area 47, Lilongwe, Malawi | 📞 +265 999 123 456</p>
    <p style="margin: 5px 0;">✉️ info@premiumpoultry.mw</p>
    <p style="margin-top: 20px; font-size: 0.9em;">© {datetime.now().year} Premium Poultry Farm. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
