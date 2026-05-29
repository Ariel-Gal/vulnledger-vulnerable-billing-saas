terraform {
  required_version = ">= 1.5.0"
}

resource "aws_s3_bucket" "invoice_exports" {
  bucket = "vulnledger-benchmark-invoice-exports"
}

resource "aws_s3_bucket_public_access_block" "invoice_exports" {
  bucket                  = aws_s3_bucket.invoice_exports.id
  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}

resource "aws_security_group" "app" {
  name = "vulnledger-benchmark-app"

  ingress {
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
