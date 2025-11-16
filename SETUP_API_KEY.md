# 🔑 Setup API Key for Hugging Face Space

## ✅ Your Space is Deployed!

**URL**: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator

---

## ⚠️ IMPORTANT: Add Your API Key Now

Your Space won't work until you add your Gemini API key as a secret.

---

## 📝 Step-by-Step Instructions

### Step 1: Get Your Gemini API Key (if you don't have one)

1. Visit https://ai.google.dev/
2. Click **"Get API Key in Google AI Studio"**
3. Sign in with your Google account
4. Click **"Create API Key"**
5. Copy the key (starts with `AIzaSy...`)

### Step 2: Add API Key to Hugging Face Space

1. **Go to your Space**: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator

2. **Click the "Settings" tab** (top right)

3. **Scroll down to "Repository secrets"** section

4. **Click "New secret"** button

5. **Fill in the form**:
   - **Name**: `GEMINI_API_KEY` (must be exactly this)
   - **Value**: Paste your API key (no quotes, no spaces)
   
   Example:
   ```
   Name: GEMINI_API_KEY
   Value: AIzaSyXXXXXXXXXXXXXXXXXXXXXXXX
   ```

6. **Click "Add" button**

### Step 3: Wait for Rebuild (2-3 minutes)

1. Go back to the **"App"** tab
2. Watch the build logs at the bottom
3. Wait for the message: **"Running on public URL..."**
4. Your app is now live! 🎉

---

## 🧪 Test Your Space

Once the build completes:

1. Visit: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator
2. Try these test queries:
   - "Check drug interactions between warfarin and aspirin"
   - "Calculate BMI for 70kg and 175cm"
   - "Schedule appointment for patient P001"

**Expected**: You should see proper responses from the AI agents!

---

## 🔍 Troubleshooting

### "Application Startup Failed"

**Problem**: API key not set or incorrect

**Solution**:
1. Go to Settings → Repository secrets
2. Check `GEMINI_API_KEY` is set correctly
3. Delete and re-add if needed
4. Settings → Factory reboot

### Build Logs Show "Invalid API Key"

**Problem**: API key format is wrong

**Solution**:
- Make sure NO quotes around the key: `AIzaSy...` (not `"AIzaSy..."`)
- Make sure NO spaces before/after the key
- Key must start with `AIzaSy`

### "Module not found" Errors

**Problem**: Requirements not installed

**Solution**:
- Check that `requirements.txt` exists in your Space
- Should already be there from deployment
- If missing, push it again from local folder

---

## ✅ After Setup Complete

### Add to Kaggle Submission:

1. **Live Demo URL**: 
   ```
   https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator
   ```

2. **In your video, mention**:
   > "I've deployed this to Hugging Face Spaces where you can try it live at the URL shown. Just type a healthcare query and see the multi-agent system in action!"

3. **In your submission description**:
   > "Try the live demo: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator"

---

## 🎯 Benefits You Get

✅ **+10 Bonus Points** for deployment  
✅ **Live Demo** judges can interact with  
✅ **Portfolio Piece** for your resume/LinkedIn  
✅ **Community Visibility** on Hugging Face  
✅ **Professional Presentation** with web UI  

---

## 📊 Your Progress

- ✅ **Deployed to Hugging Face** - Done!
- 🔑 **API Key Setup** - Do this now (2 minutes)
- 🧪 **Test Live Demo** - After API key is set
- 📝 **Add to Kaggle** - Include URL in submission

---

## 🚀 What's Next?

After your Space is working:

1. ✅ Test it thoroughly
2. ✅ Record your video (mention the live demo!)
3. ✅ Submit to Kaggle with your Space URL
4. ✅ Share on social media (optional)

---

## 📞 Need Help?

- **Hugging Face Docs**: https://huggingface.co/docs/hub/spaces
- **Space URL**: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator
- **Settings**: https://huggingface.co/spaces/Shib-Sankar-Das/SmartHealth-Care-Coordinator/settings

---

**🎉 Congratulations on deploying your first Hugging Face Space!**
