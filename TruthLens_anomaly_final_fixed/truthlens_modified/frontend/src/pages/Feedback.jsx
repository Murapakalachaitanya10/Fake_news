import {useState} from "react";


function Feedback(){
    const [formData,setFormData]=useState({
        name:"",
        email:"",
        rating:5,
        feedback:"",
        category:"Suggestion",

    });
    const handleChange=(e)=>{
        setFormData({
            ...formData,
            [e.target.name]:e.target.value,
        });
    }

    const handleSubmit=(e)=>{
        e.preventDefault();

        const existingFeedback = JSON.parse(
            localStorage.getItem("truthlens-feedback") || "[]"
        );

        const feedbackEntry = {
            ...formData,
            submittedAt: new Date().toISOString(),
        };

        existingFeedback.push(feedbackEntry);

        localStorage.setItem(
            "truthlens-feedback",
            JSON.stringify(existingFeedback)
        );

        console.log("Feedback saved to Local Storage:", feedbackEntry);
        alert("Thank you for your feedback! ❤️");
        setFormData({
      name: "",
      email: "",
      rating: "5",
      category:"Suggestion",
      feedback: "",
    });
    }
    return (
        <div className="about-page">
            <div className="container">
                <div className="about-hero text-center">
                    <div className="about-badge t-500">
                        FEEDBACK
                    </div>

                    <h1 className="mb-3">
                        Help Us Improve
                    </h1>
                    <p className="">
                        Your feedback helps us make our fake news detection system
            better and more reliable.
                    </p>

                    <div className="about-card mx-auto p-4">
                        <form onSubmit={handleSubmit}
                         className="d-flex flex-column gap-3 text-start">
                            
                                <input 
                             type="text"
                             name="name"
                             placeholder="Enter your name"
                             value={formData.name}
                             onChange={handleChange}
                             required
                             className="form-input"
                            />
                    
                          
                            <input 
                             type="email"
                             name="email"
                             placeholder="Enter your email"
                             value={formData.email}
                             onChange={handleChange}
                             className="form-input"
                            />
                            
                            <select
                            name="rating"
                            value={formData.rating}
                            onChange={handleChange}
                            className="form-input"
                            >
                                <option value="5">⭐⭐⭐⭐⭐</option>
                                <option value="4">⭐⭐⭐⭐</option>
                                <option value="3">⭐⭐⭐</option>
                                <option value="2">⭐⭐</option>
                                <option value="1">⭐</option>
                            </select>

                            <select
                               name="category"
                               value={formData.category}
                               onChange={handleChange}
                               className="form-input"
                             >
                             <option>Suggestion</option>
                             <option>Accuracy</option>
                             <option>UI</option>
                             <option>Bug</option>
                             </select>

                            <textarea
                             name="feedback"
                             placeholder="Tell us what you think..."
                           
                             value={formData.feedback}
                              
                               onChange={handleChange}
                               className="form-input form-input-textarea"
                             />

                            <button type="submit" className="btn home-btn ">
                              Submit Feedback
                             </button>

                        </form>
                    </div>
                </div>
            </div>
        </div>
    )
    
}

export default Feedback;