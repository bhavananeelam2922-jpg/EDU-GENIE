# 6. Project Testing

## 6.1 Testing Overview

Testing was performed on the EduGenie application to verify that the implemented features work correctly and that users can interact with the system successfully.

The testing process focused on checking the frontend interface, backend API functionality, Google Gemini integration, and the major learning features of the application.

## 6.2 Testing Objectives

The main objectives of testing were:

* To verify that the EduGenie application starts successfully.
* To verify that the frontend interface works correctly.
* To verify communication between the frontend and backend.
* To verify that the Google Gemini integration works correctly.
* To verify the major learning features.
* To identify and resolve errors encountered during development.
* To ensure that the final working model provides the expected responses.

## 6.3 Testing Environment

The application was tested in a local development environment.

### Environment Used

* **Operating System:** Windows
* **Programming Language:** Python
* **Backend:** FastAPI
* **Server:** Uvicorn
* **AI Model:** Google Gemini
* **Frontend:** HTML and CSS
* **Browser:** Google Chrome
* **Development Tool:** Visual Studio Code

## 6.4 Functional Testing

Functional testing was performed to verify whether the major features of EduGenie produced the expected results.

| Test Case | Feature Tested            | Expected Result                                      | Result |
| --------- | ------------------------- | ---------------------------------------------------- | ------ |
| TC01      | Application Startup       | Application should start successfully                | Pass   |
| TC02      | Home Page                 | EduGenie interface should load correctly             | Pass   |
| TC03      | Question & Answer         | AI should generate a relevant response               | Pass   |
| TC04      | Quiz Generation           | AI should generate quiz questions                    | Pass   |
| TC05      | Concept Explanation       | AI should provide an explanation                     | Pass   |
| TC06      | Content Summarization     | AI should generate a summary                         | Pass   |
| TC07      | Frontend Interaction      | User should be able to submit requests               | Pass   |
| TC08      | Backend API Communication | Requests should reach the backend successfully       | Pass   |
| TC09      | Gemini Integration        | Gemini should process valid requests                 | Pass   |
| TC10      | Final Working Model       | Application should perform the implemented functions | Pass   |

## 6.5 Application Startup Testing

The application was started using the Uvicorn server.

The home endpoint was checked to confirm that the backend application was running successfully.

The application was then opened through the local web browser to verify that the EduGenie interface was accessible.

**Expected Result:** The application should start without errors and the EduGenie interface should be accessible.

**Actual Result:** The application started successfully and the interface was accessible through the browser.

**Status:** Pass

## 6.6 Question and Answer Testing

The Question and Answer functionality was tested by entering educational questions through the EduGenie interface.

The request was sent to the backend, processed using Google Gemini, and the generated response was displayed to the user.

**Expected Result:** EduGenie should generate an appropriate educational response.

**Actual Result:** The system generated an AI-based response for the submitted question.

**Status:** Pass

## 6.7 Quiz Generation Testing

The Quiz Generation feature was tested by providing an educational topic.

The request was processed by the backend and sent to Google Gemini for generating quiz content.

**Expected Result:** The system should generate quiz questions related to the requested topic.

**Actual Result:** The quiz generation feature was tested through the application and the working model was verified.

**Status:** Pass

## 6.8 Concept Explanation Testing

The Concept Explanation functionality was tested by submitting an educational concept through the interface.

The backend processed the request and generated an explanation using the Gemini model.

**Expected Result:** The system should provide a clear explanation of the requested concept.

**Actual Result:** The explanation feature was successfully tested using the working application.

**Status:** Pass

## 6.9 Content Summarization Testing

The summarization functionality was tested by providing educational content to the application.

The content was processed and sent to the Generative AI model for summarization.

**Expected Result:** The system should return a concise summary of the provided content.

**Actual Result:** The summarization functionality was tested successfully.

**Status:** Pass

## 6.10 Error Handling and Debugging

During development and testing, some application errors were encountered while testing certain backend functions.

Server logs and error messages were used to identify the source of the issues. The application code and configuration were reviewed and corrected where required.

After making the necessary corrections, the affected functionality was tested again to verify the final working condition.

This debugging process helped improve the reliability of the final working model.

## 6.11 Integration Testing

Integration testing was performed to verify communication between the major components of EduGenie.

The following components were checked together:

```text
User
  ↓
Frontend Interface
  ↓
FastAPI Backend
  ↓
Google GenAI SDK
  ↓
Google Gemini
  ↓
Generated Response
  ↓
FastAPI Backend
  ↓
Frontend Interface
  ↓
User
```

The integration testing confirmed that the frontend, backend, and Generative AI components could work together as intended.

**Status:** Pass

## 6.12 Final Testing Result

The final EduGenie application was tested using the implemented learning features.

The major application functions were verified through the working model, screenshots, and demonstration video.

The testing process confirmed that the final application was functioning as intended and was ready for documentation and demonstration.

## 6.13 Testing Evidence

The following testing evidence was collected:

* Application interface screenshots
* Feature testing screenshots
* Successful output screenshots
* Backend execution evidence
* Final working model
* Demonstration video

These materials provide evidence of the testing and successful execution of the EduGenie application.

## 6.14 Conclusion

The testing phase confirmed that EduGenie successfully integrates its frontend, FastAPI backend, and Google Gemini Generative AI functionality.

The major learning features were tested and verified using the completed working model. Issues identified during development were debugged and resolved before final submission.

Therefore, the EduGenie application was considered ready for the documentation and demonstration phases.
