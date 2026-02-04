# Smart Parking System - Hourly License Plate Analysis
# Visualizes hourly distribution of detected license plates

# Hourly license plate data
hours <- 0:23  # Hour of the day
counts <- c(3, 5, 2, 6, 4, 4, 2, 6, 4, 7, 6, 4, 2, 7, 5, 6, 4, 5, 2, 2, 2, 5, 5, 2)

# Create the bar chart
png("hourly_plate_count.png", width=800, height=600)
barplot(counts, 
        names.arg=sprintf("%02d:00", hours),
        main="Hourly License Plate Detection Count",
        xlab="Hour of the Day",
        ylab="Number of License Plates Detected",
        col="steelblue",
        border="white",
        las=2)  # Rotate x-axis labels

# Add grid
grid(nx=NA, ny=NULL, col="gray", lty="dotted")

# Add value labels on top of bars
text(x=barplot(counts, plot=FALSE), 
     y=counts, 
     labels=counts, 
     pos=3, 
     cex=0.8)

dev.off()

# Display summary statistics
cat("\n=== Summary Statistics ===\n")
cat(sprintf("Total plates detected: %d\n", sum(counts)))
cat(sprintf("Average per hour: %.2f\n", mean(counts)))
cat(sprintf("Peak hour: %02d:00 (%d plates)\n", hours[which.max(counts)], max(counts)))
cat(sprintf("Minimum hour: %02d:00 (%d plates)\n", hours[which.min(counts)], min(counts)))