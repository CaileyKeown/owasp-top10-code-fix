function authenticateUser(req, res, next) {
    // Example authenticated user
    req.user = {
        id: "123",
        role: "user"
    };
    next();
}

app.get('/profile/:userId', authenticateUser, async (req, res) => {
    try {
        // Only allow users to view their own profile
        // unless they are an admin
        if (req.user.id !== req.params.userId && req.user.role !== 'admin') {
            return res.status(403).json({ error: 'Forbidden' });
        }

        const user = await User.findById(req.params.userId).select('_id username email');

        if (!user) {
            return res.status(404).json({ error: 'User not found' });
        }

        res.json(user);
    } catch (err) {
        res.status(500).json({ error: 'Server error' });
    }
});