import { useState } from 'react';

import { sendContactMessage } from '../services/api';

function Contact() {

    const [formData, setFormData] = useState({
        name: '',
        email: '',
        subject: '',
        message: ''
    });

    const [status, setStatus] = useState('');

    const [loading, setLoading] = useState(false);


    // Handle input changes
    function handleChange(e) {

        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });

    }


    // Submit contact form
    async function handleSubmit(e) {

        e.preventDefault();

        setLoading(true);
        setStatus('');

        try {

            const result = await sendContactMessage(formData);

            setStatus(result.message || 'Thanks for contacting us. We will be in touch soon.');

            setFormData({
                name: '',
                email: '',
                subject: '',
                message: ''
            });

        } catch (error) {

            setStatus('Error: ' + error.message);

        } finally {

            setLoading(false);

        }

    }


    return (

        <main className="contact-container">

            <h2>Contact Us</h2>

            <p>We would love to hear from you.</p>

            <form onSubmit={handleSubmit}>

                <label>Full Name</label>

                <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    placeholder="Enter your name"
                    required
                />

                <label>Email Address</label>

                <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    placeholder="Enter your email"
                    required
                />

                <label>Subject</label>

                <input
                    type="text"
                    name="subject"
                    value={formData.subject}
                    onChange={handleChange}
                    placeholder="Enter subject"
                    required
                />

                <label>Message</label>

                <textarea
                    name="message"
                    value={formData.message}
                    onChange={handleChange}
                    placeholder="Write your message..."
                    required
                />

                <button type="submit" disabled={loading}>
                    {loading ? 'Sending...' : 'Submit Message'}
                </button>

            </form>

            {status && <p className="form-status">{status}</p>}

        </main>

    );

}

export default Contact;